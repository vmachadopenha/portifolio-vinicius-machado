import json
dados = json.load(open("/home/claude/portfolio-itracker/dados.json", encoding="utf-8"))
tpl = open("/home/claude/portfolio-itracker/modelo.html", encoding="utf-8").read()
open("/home/claude/portfolio-itracker/index.html", "w", encoding="utf-8").write(
    tpl.replace("__DADOS__", json.dumps(dados, ensure_ascii=False)))
print("index.html gerado")
