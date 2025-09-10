# ProjetoDashboard
Criando Dashboard com Python . Utilizar Python para construir Dashboards não é uma ideia comum. Ferramentas low-code como Power BI apresentam uma curva de aprendizado muito menor do que uma linguagem de programação.


Dashboard de Faturamento Supermarket

Esse projeto é um dashboard interativo que mostra como uma rede de supermercados está faturando. A ideia é deixar tudo visual e fácil de entender, com gráficos bem claros pra ver como cada cidade, produto e forma de pagamento está performando. Usei Streamlit, Pandas e Plotly pra criar os gráficos e a interação.

O que ele faz

Filtro por mês: na lateral tem um selectbox que deixa você escolher o mês que quer analisar. A partir disso, todos os gráficos mostram só os dados daquele mês.

Faturamento por dia: gráfico de barras que mostra quanto a loja faturou a cada dia, separado por cidade. Dá pra ver rapidinho quais dias foram melhores ou piores.

Faturamento por tipo de produto: gráfico horizontal mostrando quanto cada linha de produto faturou ao longo do mês, também separado por cidade. Dá pra sacar quais produtos estão vendendo mais.

Faturamento por filial: aqui a gente soma todo o faturamento de cada cidade e mostra em um gráfico de barras. Fica fácil ver qual filial está performando melhor.

Faturamento por tipo de pagamento: gráfico de pizza que mostra qual forma de pagamento mais gerou faturamento (cartão de crédito, dinheiro, etc).

Avaliações das filiais: gráfico mostrando a média das avaliações que os clientes deram pra cada cidade. Dá pra entender como os clientes estão percebendo cada loja.

Como foi feito

Carreguei os dados do CSV usando Pandas.

Converti a coluna de datas pro formato correto (datetime) pra poder trabalhar melhor.

Criei uma coluna de mês no formato AAAA-MM usando lambda, assim dá pra filtrar por mês no selectbox.

Ordenei o DataFrame pelas datas pra ficar certinho nos gráficos.

Usei Plotly Express pra criar todos os gráficos de forma interativa e bonita.

Organizei os gráficos em colunas usando st.columns() do Streamlit, deixando tudo visual e fácil de comparar.

Tecnologias usadas

Python

Pandas pra manipulação de dados

Plotly Express pra gráficos interativos

Streamlit pra criar o dashboard

-----------------------------------------

Run do streamlit = python -m streamlit run dashboard.py <- Por conta do meu github na hora