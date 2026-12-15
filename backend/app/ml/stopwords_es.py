"""Stopwords en español, sin tildes (se comparan después de quitarlas)."""

# Sin palabras que señalan urgencia o spam (ahora, ya, antes, dia).
STOPWORDS = frozenset(
    """
    a aca ademas ahi al algo algunas algunos alla alli ante aquel aquella
    aquellas aquello aquellos aqui asi aun aunque bastante cada casi como
    con contra cual cuales cuando cuanta cuantas cuanto cuantos cuya cuyas
    cuyo cuyos de del demasiado desde dice dicho dijo donde dos durante e el
    ella ellas ello ellos en entonces entre era eran eras eres es esa esas
    ese eso esos esta estaba estaban estado estais estamos estan estar
    estara estare estaria estas este esto estos estoy fue fueron fui ha
    habeis haber habia habian habra hace hacen hacer hacia hago han has
    hasta hay he hemos hubo iba ido ir jamas la las le les lo los luego mas
    me mediante menos mi mia mias mientras mio mios mis misma mismas mismo
    mismos mucho muchos muy nada ni no nos nosotros nuestra nuestras nuestro
    nuestros nunca o os otra otras otro otros para pero poco podemos podria
    por porque puede pueden puedo pues que quien quienes se sea sean segun
    ser sera seran seria si sido siempre sin sino sobre sois solo somos son
    soy su sus suya suyo tal tales tambien tanto te tendra tenemos tener
    tengo tenia tenian ti tiene tienen todavia todo todos tras tu tus
    tuvieron tuvo tuya tuyo un una unas uno unos usted ustedes vamos van
    veces vez vosotros voy vuestra vuestro y yo
    """.split()
)
