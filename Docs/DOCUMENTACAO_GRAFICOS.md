# 📊 Documentação dos Gráficos - Dashboard PRF

**Sistema Interativo de Análise de Acidentes**  
*Polícia Rodoviária Federal do Paraná*  
*Dados: 2023-2024*

---

## 📋 Índice

1. [Visão Geral](#-visão-geral)
2. [KPIs Principais](#-kpis-principais)
3. [Gráficos de Análise Temporal](#-gráficos-de-análise-temporal)
4. [Gráficos de Análise Geográfica](#-gráficos-de-análise-geográfica)
5. [Gráficos de Análise de Segurança](#️-gráficos-de-análise-de-segurança)
6. [Gráficos de Análise Demográfica](#-gráficos-de-análise-demográfica)
7. [Gráficos de Análise Comparativa](#-gráficos-de-análise-comparativa)
8. [Gráficos de Análise de Infraestrutura](#️-gráficos-de-análise-de-infraestrutura)
9. [Como Interpretar os Dados](#-como-interpretar-os-dados)

---

## 📊 Visão Geral

O Dashboard PRF contém **20 tipos de gráficos diferentes** que analisam os acidentes de trânsito nas rodovias federais do Paraná. Cada gráfico foi projetado para fornecer insights específicos sobre diferentes aspectos dos acidentes rodoviários.

### Dados Analisados
- **Período**: 2023-2024
- **Fonte**: Banco de Dados PRF (SQL Server)
- **Abrangência**: Rodovias Federais do Paraná
- **Registros**: Milhares de ocorrências de acidentes

---

## 📈 KPIs Principais

### 1. Métricas Centrais
**Localização no Dashboard**: Topo da página principal

#### Elementos Exibidos:
- 🚨 **Total de Acidentes**: Número total de ocorrências registradas
- ☠️ **Total de Mortos**: Soma de todas as fatalidades
- 🏥 **Total de Feridos**: Soma de feridos leves e graves
- ✅ **Total de Ilesos**: Pessoas que saíram ilesas dos acidentes

#### Finalidade:
Fornecer uma visão imediata e quantitativa da gravidade dos acidentes nas rodovias federais do Paraná.

---

## ⏰ Gráficos de Análise Temporal

### 2. Evolução Temporal dos Acidentes
**Função**: `plot_time_series()`  
**Tipo**: Gráfico de Linha

#### O que Mostra:
- Evolução mensal dos acidentes ao longo de 2023-2024
- Tendências sazonais e padrões temporais
- Picos e vales de ocorrências

#### Insights Possíveis:
- Identificar períodos de maior incidência
- Correlacionar com eventos sazonais (férias, feriados)
- Avaliar eficácia de campanhas de prevenção

#### Elementos Visuais:
- **Linha azul**: Representa o número de acidentes por mês
- **Ponto vermelho**: Marca o mês com mais acidentes
- **Ponto azul**: Marca o mês com menos acidentes

---

### 3. Distribuição de Acidentes por Hora e Dia da Semana
**Função**: `plot_heatmap_horas_dias()`  
**Tipo**: Mapa de Calor (Heatmap)

#### O que Mostra:
- Matriz 24h x 7 dias mostrando concentração de acidentes
- Padrões de comportamento do trânsito
- Horários e dias mais perigosos

#### Como Interpretar:
- **Cores mais quentes** (vermelho/laranja): Mais acidentes
- **Cores mais frias** (amarelo/branco): Menos acidentes
- **Números nas células**: Quantidade exata de acidentes

#### Insights Típicos:
- Fins de semana têm padrões diferentes de dias úteis
- Rush hours geralmente apresentam mais acidentes
- Madrugadas podem ter acidentes mais graves

---

### 4. Acidentes por Dia da Semana x Fase do Dia
**Função**: `plot_acidentes_fase_dia()`  
**Tipo**: Gráfico de Barras Agrupadas

#### O que Mostra:
- Distribuição de acidentes por dia da semana
- Subdivisão por fase do dia (manhã, tarde, noite, madrugada)
- Padrões comportamentais semanais

#### Interpretação:
- **Barras mais altas**: Dias/períodos com mais acidentes
- **Cores diferentes**: Representam fases do dia distintas
- **Padrões**: Mostram rotinas de tráfego

---

### 5. Horários Mais Fatais
**Função**: `plot_horarios_fatais()`  
**Tipo**: Gráfico de Barras Vertical

#### O que Mostra:
- Total de mortes por hora do dia (0-23h)
- Identifica os horários mais letais
- Pico de fatalidade destacado em vermelho

#### Finalidade:
- Orientar campanhas de conscientização
- Planejar fiscalização em horários críticos
- Correlacionar com fatores como álcool e cansaço

---

### 6. Distribuição Horária dos Acidentes
**Função**: `plot_distribuicao_horaria()`  
**Tipo**: Gráfico de Barras Vertical

#### O que Mostra:
- Total de acidentes (não apenas mortes) por hora
- Padrão geral de ocorrências ao longo do dia
- Horário de pico destacado em laranja

#### Diferença do Anterior:
- Este mostra **todos os acidentes**
- O anterior mostra apenas **acidentes fatais**

---

## 🗺️ Gráficos de Análise Geográfica

### 7. Top 10 Municípios com Mais Mortes
**Função**: `plot_top_municipios_mortes()`  
**Tipo**: Gráfico de Barras Horizontal

#### O que Mostra:
- Ranking dos 10 municípios com mais fatalidades
- Valores absolutos de mortes por município
- Identificação de pontos críticos regionais

#### Utilidade:
- Priorizar ações preventivas regionais
- Alocar recursos para fiscalização
- Investigar características específicas das vias

---

### 8. Análise das Rodovias Federais (BRs)
**Função**: `plot_brs_acidentes()`  
**Tipo**: Duplo - Barras para Acidentes e Mortes

#### O que Mostra:
- **Gráfico 1**: Total de acidentes por BR
- **Gráfico 2**: Total de mortes por BR
- Ranking das 15 rodovias mais perigosas

#### Interpretação:
- BRs com mais acidentes nem sempre são as mais letais
- Permite comparar volume vs. gravidade
- Orienta investimentos em infraestrutura

---

### 9. Taxa de Mortalidade por Município
**Função**: `plot_taxa_mortalidade_municipio()`  
**Tipo**: Gráfico de Barras Horizontal

#### O que Mostra:
- Taxa percentual: mortes ÷ total de acidentes × 100
- Apenas municípios com 50+ acidentes (relevância estatística)
- Mostra eficiência/ineficiência em evitar mortes

#### Diferença do Gráfico 7:
- **Gráfico 7**: Valores absolutos de mortes
- **Este gráfico**: Percentual de letalidade

---

## ⚠️ Gráficos de Análise de Segurança

### 10. Tipos de Acidentes Mais Fatais
**Função**: `plot_tipos_acidentes_fatais()`  
**Tipo**: Gráfico de Barras Horizontal

#### O que Mostra:
- Taxa de fatalidade por tipo de acidente
- Apenas tipos com 10+ acidentes (relevância)
- Percentual de mortes em relação ao total

#### Formato dos Dados:
- **Percentual**: Taxa de letalidade
- **Entre parênteses**: (mortos/total_acidentes)

#### Insights:
- Colisões frontais geralmente são mais letais
- Capotamentos têm alta taxa de fatalidade
- Atropelamentos são críticos em áreas urbanas

---

### 11. Condição Meteorológica x Tipo de Acidente
**Função**: `plot_condicao_meteo_tipo_acidente()`  
**Tipo**: Gráfico de Barras Agrupadas

#### O que Mostra:
- Correlação entre clima e tipos de acidentes
- Top 4 condições meteorológicas mais frequentes
- Top 6 tipos de acidentes mais comuns

#### Utilidade:
- Identificar riscos climáticos específicos
- Orientar condutores sobre cuidados por clima
- Planejar ações preventivas sazonais

---

### 12. Taxa de Fatalidade por Tipo de Veículo
**Função**: `plot_veiculos_fatais()`  
**Tipo**: Gráfico de Barras Horizontal

#### O que Mostra:
- Percentual de letalidade por categoria de veículo
- Apenas veículos com 20+ acidentes
- Identificação de veículos mais perigosos

#### Interpretação:
- Motocicletas geralmente têm alta letalidade
- Caminhões podem ter baixa taxa (proteção do condutor)
- Carros de passeio variam conforme segurança

---

## 👥 Gráficos de Análise Demográfica

### 13. Faixa Etária Mais Envolvida em Acidentes
**Função**: `plot_faixa_etaria()`  
**Tipo**: Gráfico de Barras Vertical

#### O que Mostra:
- Distribuição de envolvidos por faixa etária
- Categorias: 0-17, 18-25, 26-35, 36-50, 51-65, 66+
- Identificação do perfil etário de risco

#### Insights Típicos:
- Jovens (18-25) frequentemente são maioria
- Experiência vs. imprudência
- Políticas públicas direcionadas por idade

---

### 14. Análise por Sexo e Tipo de Envolvido
**Função**: `plot_sexo_tipo_envolvido()`  
**Tipo**: Gráfico de Barras Agrupadas

#### O que Mostra:
- Distribuição por gênero (masculino/feminino)
- Subdivisão por tipo de envolvimento (condutor, passageiro, pedestre)
- Padrões comportamentais por sexo

#### Finalidade:
- Identificar grupos de risco específicos
- Orientar campanhas de conscientização
- Analisar diferenças comportamentais

---

## 📊 Gráficos de Análise Comparativa

### 15. Comparativo 2023 vs 2024
**Função**: `plot_comparativo_2023_2024()`  
**Tipo**: Gráfico Combinado (Barras + Linha)

#### O que Mostra:
- **Barras azuis**: Acidentes em 2023
- **Barras laranjas**: Acidentes em 2024
- **Linha vermelha**: Variação percentual
- Top 15 municípios com maiores variações

#### Como Interpretar:
- **Variação positiva**: Aumento de acidentes
- **Variação negativa**: Redução de acidentes
- **Barras**: Valores absolutos por ano

---

### 16. Acidentes: Fins de Semana vs Dias Úteis
**Função**: `plot_fim_semana_vs_util()`  
**Tipo**: Gráfico de Pizza

#### O que Mostra:
- Proporção de acidentes em dias úteis vs fins de semana
- Percentuais e números absolutos
- Padrões de mobilidade urbana

#### Definições:
- **Dias Úteis**: Segunda a sexta-feira
- **Fins de Semana**: Sábado e domingo

---

## 🏗️ Gráficos de Análise de Infraestrutura

### 17. Tipos de Pista com Mais Mortos
**Função**: `plot_tipos_pista_mortos()`  
**Tipo**: Duplo - Mortos Totais + Taxa de Mortalidade

#### O que Mostra:
- **Gráfico 1**: Total de mortes por tipo de pista
- **Gráfico 2**: Taxa de mortalidade percentual
- Características da infraestrutura viária

#### Tipos de Pista Comuns:
- Pista simples/dupla
- Com/sem canteiro central
- Com/sem acostamento

---

### 18. Acidentes por Estação do Ano e Tipo de Pista
**Função**: `plot_estacoes_tipo_pista()`  
**Tipo**: Gráfico de Barras Agrupadas

#### O que Mostra:
- Sazonalidade dos acidentes
- Interação entre clima e infraestrutura
- Top 6 tipos de pista mais relevantes

#### Estações:
- **Verão**: Dezembro, Janeiro, Fevereiro
- **Outono**: Março, Abril, Maio
- **Inverno**: Junho, Julho, Agosto
- **Primavera**: Setembro, Outubro, Novembro

---

### 19. Principais Causas por Fase do Dia
**Função**: `plot_causas_fase_dia()`  
**Tipo**: Gráfico de Barras Agrupadas

#### O que Mostra:
- Distribuição das principais causas de acidentes
- Variação por período do dia
- Top 8 causas mais frequentes

#### Insights Possíveis:
- Sono/cansaço mais comum na madrugada
- Velocidade excessiva em horários de rush
- Álcool predominante à noite/madrugada

---

## 📚 Como Interpretar os Dados

### 🎯 Dicas Gerais de Interpretação

#### 1. **Cores nos Gráficos**
- **Vermelho/Tons Quentes**: Geralmente indicam maior gravidade ou quantidade
- **Azul/Tons Frios**: Representam normalidade ou menor intensidade
- **Verde**: Frequentemente associado a situações positivas
- **Laranja**: Destaca picos ou situações de atenção

#### 2. **Tipos de Visualização**

**Gráficos de Barras**:
- Facilitam comparação entre categorias
- Altura/comprimento representa quantidade
- Úteis para rankings e distribuições

**Gráficos de Pizza**:
- Mostram proporções do total
- Ideal para comparar partes de um todo
- Percentuais somam 100%

**Mapas de Calor**:
- Mostram padrões em duas dimensões
- Cores representam intensidade
- Revelam correlações complexas

**Gráficos de Linha**:
- Ideais para mostrar evolução temporal
- Tendências e sazonalidades
- Picos e declínios ao longo do tempo

#### 3. **Filtros Interativos**
Todos os gráficos respondem aos filtros do sidebar:
- **Período**: Selecione datas específicas
- **Localização**: Filtre por municípios/BRs
- **Gravidade**: Foque em tipos específicos de acidentes
- **Condições**: Analise por clima, fase do dia, etc.

### 📋 Metodologia dos Dados

#### **Critérios de Filtragem**:
- Alguns gráficos aplicam filtros mínimos (ex: 50+ acidentes) para relevância estatística
- Dados inconsistentes ou nulos são tratados automaticamente
- Rankings geralmente mostram "Top N" para clareza visual

#### **Cálculos Importantes**:
- **Taxa de Mortalidade**: (Mortos ÷ Total Acidentes) × 100
- **Variação Percentual**: ((Ano2 - Ano1) ÷ Ano1) × 100
- **Faixas Etárias**: Agrupamentos padronizados para análise

### 🚨 Limitações e Considerações

#### **Qualidade dos Dados**:
- Dependem da qualidade do registro policial
- Alguns campos podem ter informações incompletas
- Critérios de classificação podem variar ao longo do tempo

#### **Interpretação Estatística**:
- Correlação não implica causalidade
- Números pequenos podem ter alta variabilidade
- Considere contexto socioeconômico e geográfico

#### **Uso Responsável**:
- Dados são para análise e tomada de decisão
- Não substituem investigações detalhadas
- Considere fatores externos não capturados

---

## 📞 Informações Técnicas

### **Tecnologias Utilizadas**:
- **Backend**: Python + Streamlit
- **Visualização**: Matplotlib + Seaborn
- **Banco de Dados**: SQL Server (Tabelas: Dados_2023, Dados_2024)
- **Interface**: HTML/CSS customizado

### **Estrutura dos Dados**:
- **Campos Principais**: Data, localização, causa, gravidade, envolvidos
- **Métricas**: Mortos, feridos leves, feridos graves, ilesos
- **Categorização**: Tipo de acidente, veículo, pista, clima

### **Atualizações**:
- Dashboard conectado ao banco de dados oficial da PRF
- Dados atualizados conforme disponibilidade oficial
- Filtros aplicados em tempo real

---

## 📋 Checklist para Análise Efetiva

### ✅ **Antes de Analisar**:
- [ ] Definir objetivo da análise
- [ ] Aplicar filtros relevantes
- [ ] Verificar período de dados
- [ ] Considerar sazonalidades

### ✅ **Durante a Análise**:
- [ ] Comparar múltiplos gráficos
- [ ] Buscar padrões consistentes
- [ ] Questionar anomalias
- [ ] Correlacionar com eventos externos

### ✅ **Após a Análise**:
- [ ] Documentar insights principais
- [ ] Validar conclusões com dados históricos
- [ ] Propor ações baseadas em evidências
- [ ] Monitorar resultados das intervenções

---

*Documento gerado automaticamente pelo Sistema de Análise PRF*  
*Última atualização: Outubro 2025*  
*Para dúvidas técnicas, consulte a equipe de TI da PRF/PR*

---

### 📈 Resumo Executivo dos Gráficos

| Gráfico | Tipo | Finalidade Principal | Insight Chave |
|---------|------|---------------------|---------------|
| KPIs | Métricas | Visão geral quantitativa | Magnitude do problema |
| Evolução Temporal | Linha | Tendências ao longo do tempo | Sazonalidade |
| Heatmap Horas/Dias | Mapa de Calor | Padrões temporais detalhados | Horários críticos |
| Fase do Dia | Barras Agrupadas | Distribuição por período | Rotinas de trânsito |
| Horários Fatais | Barras | Letalidade por hora | Horários mais perigosos |
| Distribuição Horária | Barras | Volume por hora | Picos de movimento |
| Top Municípios Mortes | Barras Horizontais | Ranking regional fatal | Pontos críticos regionais |
| Análise BRs | Barras Duplas | Rodovias mais perigosas | Priorização de investimento |
| Taxa Mortalidade Municípios | Barras Horizontais | Eficiência em evitar mortes | Qualidade do atendimento |
| Tipos Acidentes Fatais | Barras Horizontais | Periculosidade por tipo | Tipos mais letais |
| Clima vs Acidente | Barras Agrupadas | Influência meteorológica | Riscos climáticos |
| Veículos Fatais | Barras Horizontais | Segurança por categoria | Vulnerabilidade veicular |
| Faixa Etária | Barras | Perfil demográfico | Grupos de risco |
| Sexo e Envolvimento | Barras Agrupadas | Padrões por gênero | Diferenças comportamentais |
| Comparativo 2023-2024 | Barras + Linha | Evolução anual | Tendências anuais |
| Fins de Semana vs Úteis | Pizza | Distribuição semanal | Padrões de mobilidade |
| Tipos de Pista | Barras Duplas | Segurança viária | Infraestrutura crítica |
| Estações vs Pista | Barras Agrupadas | Sazonalidade da infraestrutura | Condições sazonais |
| Causas por Fase | Barras Agrupadas | Causas por período | Fatores temporais |

Este documento serve como guia completo para interpretação e uso eficaz de todos os gráficos disponíveis no Dashboard PRF. 📊🚔