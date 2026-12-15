from datetime import UTC, datetime, timedelta

from app.services.microsoft_graph import GraphError, TokenSet


class FakeGraphService:
    """Sustituto de MicrosoftGraphService para tests (se inyecta con dependency_overrides)."""

    def __init__(self, email="cuenta@outlook.com", fail_exchange=False, fail_refresh=False):
        self.email = email
        self.fail_exchange = fail_exchange
        self.fail_refresh = fail_refresh
        self.refresh_calls = 0

    def build_authorization_url(self, user_id: int) -> str:
        return f"https://login.example.test/authorize?user={user_id}"

    def exchange_code(self, code: str) -> TokenSet:
        if self.fail_exchange:
            raise GraphError("Microsoft respondió 400")
        return self._tokens("access-" + code, "refresh-" + code)

    def refresh_token(self, refresh_token: str) -> TokenSet:
        self.refresh_calls += 1
        if self.fail_refresh:
            raise GraphError("Microsoft respondió 400")
        return self._tokens("access-nuevo", refresh_token)

    def get_me(self, access_token: str) -> str:
        return self.email

    @staticmethod
    def _tokens(access: str, refresh: str) -> TokenSet:
        return TokenSet(access, refresh, datetime.now(UTC) + timedelta(hours=1))
