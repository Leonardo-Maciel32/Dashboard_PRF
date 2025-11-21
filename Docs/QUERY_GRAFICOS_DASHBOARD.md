# 📄 Documento de Query SQL dos Gráficos do Dashboard PRF

## 1. Query SQL Base Utilizada

Todos os gráficos do dashboard partem da seguinte consulta SQL, que une os dados de 2023 e 2024:

```sql
SELECT id_data_inversa, dia_semana, horario, uf, br, km, municipio, 
       causa_acidente, tipo_acidente, classificacao_acidente, 
       fase_dia, condicao_metereologica, tipo_pista,
       tracado_via, tipo_veiculo, marca, ano_fabricacao_veiculo,
       tipo_envolvido, estado_fisico, idade, sexo,
       ilesos, feridos_leves, feridos_graves, mortos,
       regional, uop
FROM Dados_2023 WHERE uf='PR' 
UNION ALL 
SELECT id_data_inversa, dia_semana, horario, uf, br, km, municipio, 
       causa_acidente, tipo_acidente, classificacao_acidente, 
       fase_dia, condicao_metereologica, tipo_pista,
       tracado_via, tipo_veiculo, marca, ano_fabricacao_veiculo,
       tipo_envolvido, estado_fisico, idade, sexo,
       ilesos, feridos_leves, feridos_graves, mortos,
       regional, uop
FROM Dados_2024 WHERE uf='PR'
```

Essa query retorna todos os registros de acidentes das tabelas `Dados_2023` e `Dados_2024` para o estado do Paraná.

---

## 2. Como cada gráfico mensura os dados

Após a query acima, cada gráfico faz um agrupamento/contagem diferente no Pandas. Exemplos:

- **KPIs Principais**:  
  - Total de acidentes: `len(df.groupby([...]))`
  - Total de mortos: `df['mortos'].sum()`
  - Total de feridos: `df['feridos_leves'].sum() + df['feridos_graves'].sum()`
  - Total de ilesos: `df['ilesos'].sum()`

- **Evolução Temporal**:  
  - Agrupamento por mês/ano: `df.groupby('mes_ano').size()`

- **Heatmap Horas/Dias**:  
  - Tabela cruzada: `pd.crosstab(df['hora'], df['dia_semana'])`

- **Distribuição por Gravidade**:  
  - Contagem: `df['gravidade_acidente'].value_counts()`

- **Distribuição por Fase do Dia**:  
  - Contagem: `df['fase_dia'].value_counts()`

- **Top Municípios com Mais Mortes**:  
  - Agrupamento: `df.groupby('municipio')['mortos'].sum().sort_values(ascending=False).head(10)`

- **Municípios com Mais Acidentes**:  
  - Contagem: `df['municipio'].value_counts().head(15)`

- **Comparativo 2023 vs 2024**:  
  - Agrupamento por município e ano: `df.groupby(['municipio', 'ano']).size().unstack()`

- **Tipos de Acidentes Mais Fatais**:  
  - Taxa: `df.groupby('tipo_acidente').apply(lambda x: x['mortos'].sum() / len(x))`

- **Faixa Etária Mais Envolvida**:  
  - Contagem: `df['faixa_etaria'].value_counts()`

- **Veículos Mais Envolvidos**:  
  - Contagem: `df['tipo_veiculo'].value_counts().head(10)`

- **Causas de Acidente por Fase do Dia**:  
  - Agrupamento: `df.groupby(['fase_dia', 'causa_acidente']).size().unstack(fill_value=0)`

- **Condição Meteorológica vs Tipo de Acidente**:  
  - Agrupamento: `df.groupby(['condicao_metereologica', 'tipo_acidente']).size().unstack(fill_value=0)`

- **Taxa de Mortalidade por Município**:  
  - Cálculo: `(df.groupby('municipio')['mortos'].sum() / df.groupby('municipio').size()) * 100`

- **Acidentes por Estação do Ano e Tipo de Pista**:  
  - Agrupamento: `df.groupby(['estacao', 'tipo_pista']).size().unstack(fill_value=0)`

- **Horários Mais Fatais**:  
  - Agrupamento: `df.groupby('hora')['mortos'].sum()`

---

## 3. Observações

- Todos os filtros (data, município, BR, gravidade, etc.) são aplicados no DataFrame após o carregamento da query.
- Os agrupamentos são feitos em Python, não em SQL, para permitir flexibilidade nos filtros interativos.
- Para cada gráfico, a lógica de agrupamento pode ser consultada nas funções `plot_*` do arquivo `dashboard_interativo_tcc.py`.

---

*Documento gerado automaticamente pelo Dashboard PRF – 2025*
