def localizar(faixas, codigo):
    """Recebe o código exato. Devolva o registro ou None."""
    for f in faixas:
        if f["codigo"] == codigo:
            return f
    return None


def minutos_restantes(faixas):
    """O número atual do painel está errado. Corrija o cálculo."""
    total=0
    for f in faixas:
        if f["tocada"]  ==  False:
            total = total  +  f["minutos"]
    return total


def registrar(faixas, texto):
    """Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""
    cod = texto.strip( )
    cod = cod.upper()
    if cod ==  "":
        return  "vazio"
    achou = localizar( faixas, cod )
    if achou == None:
        return  "inexistente"
    if achou["tocada"]  == True:
        return "repetida"
    achou["tocada"]=True
    return  "ok"


# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
# é o if f["codigo"] == codigo dentro do localizar. A7 e D8 tem o msm titulo mas o codigo é diferente
#
# 2. Total após o primeiro envio e motivo:
# no começo B2 ja tocou entao sobra A7(3) + C5(4) + D8(2) = 9 min. quando manda " d8 " a D8 fica marcada como tocada e o total vira A7(3) + C5(4) = 7 min
#
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
# ia marca a A7 pq é a primeira "Maré" q aparece em dados.py. ai a conta fica C5(4) + D8(2) = 6 min
