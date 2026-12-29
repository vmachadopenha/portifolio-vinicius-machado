# Painel de Fechamento Mensal (portfólio)

Demonstração de análise de fechamento mensal (DRE) por unidade de negócio, com comparativo contra Forecast, Budget, ano anterior e mês anterior.

**Todos os dados, nomes de empresas, unidades e anos são fictícios.** Os valores foram gerados por script (`gerar_dados.py`) e não correspondem a nenhuma empresa real.

## Arquivos
- `index.html`: painel interativo (abre direto no navegador, sem instalação).
- `dados.json`: base fictícia usada pelo painel.
- `gerar_dados.py`: gera a base fictícia.
- `montar_site.py` + `modelo.html`: montam o `index.html` a partir do modelo e da base.

## Como ver
Abra `index.html` no navegador. Os gráficos carregam o Chart.js pelo CDN do jsDelivr, então é preciso internet.
