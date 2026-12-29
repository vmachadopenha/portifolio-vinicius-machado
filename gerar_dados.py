"""Gera dados 100% fictícios para o portfólio de análise de fechamento (DRE).
Estrutura inspirada em rotinas de planejamento financeiro; nenhum valor real é usado.
Empresa fictícia: Grupo Meridian Logística. Ano fictício: 2029.
"""
import json, random

random.seed(29)
MESES = ["Jan","Fev","Mar","Abr","Mai","Jun","Jul","Ago","Set","Out","Nov","Dez"]
ULTIMO = 11  # fechamento até novembro
BUS = {
    "Porto Norte":      {"base": 9200,  "crescimento": 0.012},
    "Rota Sul":         {"base": 6100,  "crescimento": 0.008},
    "Cabotagem Leste":  {"base": 4300,  "crescimento": 0.015},
    "Depot Vale":       {"base": 2800,  "crescimento": 0.004},
    "Ferrovia Oeste":   {"base": 1900,  "crescimento": -0.006},
}
CENTROS = [("Operacional", 0.0), ]

def serie(base, cres, ruido=0.03):
    out = []
    for m in range(12):
        v = base * (1 + cres) ** m * (1 + random.uniform(-ruido, ruido))
        out.append(round(v, 1))
    return out

def linhas(receita_bruta):
    """Monta a DRE de uma BU/mês a partir da receita bruta fictícia (R$ mil)."""
    ded = receita_bruta * random.uniform(0.11, 0.14)
    rl = receita_bruta - ded
    mp = rl * random.uniform(0.27, 0.31)
    ef = rl * random.uniform(0.17, 0.20)
    adm = rl * random.uniform(0.04, 0.06)
    ebitda = rl - mp - ef - adm
    da = rl * random.uniform(0.035, 0.045)
    ebit = ebitda - da
    fin = -rl * random.uniform(0.012, 0.018)
    ir = -max(ebit + fin, 0) * 0.34
    rliq = ebit + fin + ir
    custos = {
        "Transporte de terceiros": rl * random.uniform(0.07, 0.09),
        "Combustível": rl * random.uniform(0.06, 0.08),
        "Transporte ferroviário": rl * random.uniform(0.03, 0.04),
        "Manutenção de equipamentos": rl * random.uniform(0.025, 0.035),
        "Manutenção de pneus e baterias": rl * random.uniform(0.008, 0.012),
    }
    manpower = {
        "Salários": mp * 0.56,
        "Benefícios": mp * 0.18,
        "Horas extras": mp * random.uniform(0.07, 0.10),
        "Serviços contratados": mp * 0.12,
        "Treinamento": mp * 0.02,
    }
    return {
        "rb": round(receita_bruta, 1), "ded": round(-ded, 1), "rl": round(rl, 1),
        "mp": round(-mp, 1), "ef": round(-ef, 1), "adm": round(-adm, 1),
        "ebitda": round(ebitda, 1), "da": round(-da, 1), "ebit": round(ebit, 1),
        "fin": round(fin, 1), "ir": round(ir, 1), "rliq": round(rliq, 1),
        "custos": {k: round(-v, 1) for k, v in custos.items()},
        "manpower": {k: round(-v, 1) for k, v in manpower.items()},
    }

def cenario(fator):
    dados = {}
    for bu, p in BUS.items():
        rb = serie(p["base"] * fator, p["crescimento"])
        dados[bu] = [linhas(x) for x in rb]
    return dados

real = cenario(1.00)
forecast = cenario(1.03)
budget = cenario(1.05)
ano_ant = cenario(0.94)

def consolida(d):
    cons = []
    for m in range(12):
        soma = {}
        for bu in d:
            for k, v in d[bu][m].items():
                if isinstance(v, dict):
                    soma.setdefault(k, {})
                    for kk, vv in v.items():
                        soma[k][kk] = round(soma[k].get(kk, 0) + vv, 1)
                else:
                    soma[k] = round(soma.get(k, 0) + v, 1)
        cons.append(soma)
    return cons

out = {
    "empresa": "Grupo Meridian Logística (dados fictícios)",
    "ano": 2029,
    "ultimo_mes": ULTIMO,
    "meses": MESES,
    "bus": list(BUS.keys()),
    "cenarios": {
        "Real": {**real, "Consolidado": consolida(real)},
        "Forecast": {**forecast, "Consolidado": consolida(forecast)},
        "Budget": {**budget, "Consolidado": consolida(budget)},
        "Ano anterior": {**ano_ant, "Consolidado": consolida(ano_ant)},
    },
}
with open("/home/claude/portfolio-itracker/dados.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False)
print("ok", len(json.dumps(out)), "bytes")
