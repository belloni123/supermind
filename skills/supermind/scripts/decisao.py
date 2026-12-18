"""Contas determinísticas de apoio. Sem rede ou gravação de entradas."""
import argparse
import json
import sys
from datetime import date
from decimal import Decimal, DecimalException, ROUND_CEILING

def numero(x):
    if type(x) not in (str, int, Decimal):
        raise ValueError("use números decimais")
    v = Decimal(x)
    if not v.is_finite() or v.copy_abs() > 10**15 or v.as_tuple().exponent < -8:
        raise ValueError("valor fora do intervalo aceito")
    return v

def data(v):
    d = date.fromisoformat(v)
    if d.isoformat() != v:
        raise ValueError("use datas AAAA-MM-DD")
    return d

def taxa(par):
    if type(par) is not list or len(par) != 2:
        raise ValueError("esperado [eventos,total]")
    x, n = par
    if type(x) is not int or type(n) is not int or not 0 <= x <= n or n <= 0:
        raise ValueError("contagens inválidas ou denominador zero")
    return numero(x) / numero(n)

def comparacao(nova, referencia):
    a, b = taxa(nova), taxa(referencia)
    # Subtrair em contagens inteiras evita erro por duas divisões arredondadas.
    dif = numero(nova[0]) - numero(referencia[0]) * nova[1] / referencia[1]
    return dict(taxa_nova=a, taxa_referencia=b, diferenca_pp=dif * 100 / nova[1],
                contraste_reescalado=dif, limite="Descritivo. Não identifica efeito causal por si só.")

def recorrencia(ganho_mensal, custo_mensal, implantacao, meses):
    g, c, inicial = map(numero, (ganho_mensal, custo_mensal, implantacao))
    if type(meses) is not int or not 1 <= meses <= 1200 or min(c, inicial) < 0:
        raise ValueError("confira horizonte e despesas")
    fluxo = g - c
    prazo = None
    if inicial == 0:
        prazo = 0
    elif fluxo > 0:
        prazo = int((inicial / fluxo).to_integral_value(rounding=ROUND_CEILING))
    return dict(saldo_mensal=fluxo, acumulado=fluxo * meses - inicial,
                meses_recuperacao=prazo, deficit_recorrente=fluxo < 0,
                limite="Fluxo uniforme. Zero indica ausência de desembolso inicial. Nulo indica ausência de recuperação.")

def caixa(saldo, reserva, apuracao, revisao, movimentos):
    s, piso = numero(saldo), numero(reserva)
    ap, rv = data(apuracao), data(revisao)
    if piso < 0 or type(movimentos) is not list or not movimentos:
        raise ValueError("confira reserva e movimentos")
    eventos = []
    for linha in movimentos:
        if type(linha) is not list or len(linha) != 2:
            raise ValueError("movimento exige data e valor")
        eventos.append((data(linha[0]), numero(linha[1])))
    # Sem horário confirmado, testar débitos antes de créditos do mesmo dia.
    eventos.sort()
    saida = next((d for d,v in eventos if v < 0), None)
    entrada = next((d for d,v in eventos if v > 0), None)
    menor = s
    quebra = None
    alertas = []
    if s < piso:
        quebra = "saldo inicial"
        alertas.append("Reserva já violada na abertura.")
    if ap > rv:
        alertas.append("Revisão anterior à apuração. Use só dados já disponíveis.")
    elif ap == rv:
        alertas.append("Apuração e revisão no mesmo dia. Verifique os horários.")
    if saida and rv >= saida:
        alertas.append("Revisão não antecede o primeiro débito. Confira compromissos e horários.")
    for d,v in eventos:
        s += v
        menor = min(menor,s)
        if s < piso and quebra is None:
            quebra = d.isoformat()
            if rv >= d:
                alertas.append("Revisão tardia para proteger a reserva.")
    return dict(primeiro_debito=saida, primeira_entrada=entrada,
                saldo_final=s, menor_saldo=menor, falta_maxima=max(Decimal(0), piso-menor),
                primeira_quebra=quebra, alertas=alertas)

def unico(pares):
    dados = dict(pares)
    if len(dados) != len(pares):
        raise ValueError("campo duplicado")
    return dados

def executar():
    modos = {f.__name__: f for f in (comparacao, recorrencia, caixa)}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modo", choices=modos)
    modo = parser.parse_args().modo
    try:
        obj = json.load(sys.stdin, parse_float=Decimal, object_pairs_hook=unico)
        if not isinstance(obj, dict):
            raise ValueError("esperado objeto JSON")
        result = modos[modo](**obj)
    except (TypeError, ValueError, DecimalException, OverflowError, RecursionError):
        parser.error("Entrada inválida. Confira os campos e formatos do modo escolhido.")
    print(json.dumps(result, default=str, ensure_ascii=False))

if __name__ == "__main__":
    executar()
