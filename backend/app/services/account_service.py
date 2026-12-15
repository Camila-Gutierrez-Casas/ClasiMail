from datetime import UTC, datetime, timedelta

import jwt
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import LinkedAccount, User
from app.services.crypto import decrypt, encrypt
from app.services.microsoft_graph import GraphError, MicrosoftGraphService, TokenSet, read_state

MAX_ACTIVE_ACCOUNTS = 3
REFRESH_MARGIN = timedelta(minutes=2)


class AccountService:
    def __init__(self, db: Session):
        self.db = db

    def list_accounts(self, user_id: int) -> list[LinkedAccount]:
        query = select(LinkedAccount).where(LinkedAccount.user_id == user_id)
        return list(self.db.scalars(query.order_by(LinkedAccount.id)))

    def count_active(self, user_id: int) -> int:
        query = select(func.count()).where(
            LinkedAccount.user_id == user_id, LinkedAccount.is_active.is_(True)
        )
        return self.db.scalar(query)

    def link_from_callback(self, code: str | None, state: str | None, graph) -> bool:
        """Vincula (o reactiva) la cuenta. Devuelve False ante cualquier fallo, sin crear nada."""
        if not code or not state:
            return False
        try:
            user_id = read_state(state)
        except jwt.InvalidTokenError:
            return False
        if self.db.get(User, user_id) is None:
            return False
        try:
            tokens = graph.exchange_code(code)
            email = graph.get_me(tokens.access_token)
        except GraphError:
            return False
        account = self.db.scalar(
            select(LinkedAccount).where(
                LinkedAccount.user_id == user_id, LinkedAccount.account_email == email
            )
        )
        is_new_active = not (account and account.is_active)
        if is_new_active and self.count_active(user_id) >= MAX_ACTIVE_ACCOUNTS:
            return False
        if account is None:
            account = LinkedAccount(user_id=user_id, account_email=email)
            self.db.add(account)
        self._store_tokens(account, tokens)
        account.is_active = True
        self.db.commit()
        return True

    def revoke(self, user_id: int, account_id: int) -> bool:
        account = self.db.get(LinkedAccount, account_id)
        if account is None or account.user_id != user_id:
            return False
        self._deactivate(account)
        self.db.commit()
        return True

    def get_valid_access_token(self, account: LinkedAccount, graph: MicrosoftGraphService) -> str:
        """Access token vigente; refresca si vence en <2 min. Lanza GraphError si no se puede."""
        if not account.is_active or not account.refresh_token_enc:
            raise GraphError("La cuenta está inactiva")
        expires = account.token_expires_at
        if expires is None or expires - datetime.now(UTC) < REFRESH_MARGIN:
            try:
                tokens = graph.refresh_token(decrypt(account.refresh_token_enc))
            except GraphError:
                self._deactivate(account)
                self.db.commit()
                raise
            self._store_tokens(account, tokens)
            self.db.commit()
            return tokens.access_token
        return decrypt(account.access_token_enc)

    @staticmethod
    def _store_tokens(account: LinkedAccount, tokens: TokenSet) -> None:
        account.access_token_enc = encrypt(tokens.access_token)
        account.refresh_token_enc = encrypt(tokens.refresh_token)
        account.token_expires_at = tokens.expires_at

    @staticmethod
    def _deactivate(account: LinkedAccount) -> None:
        account.is_active = False
        account.access_token_enc = account.refresh_token_enc = account.token_expires_at = None
