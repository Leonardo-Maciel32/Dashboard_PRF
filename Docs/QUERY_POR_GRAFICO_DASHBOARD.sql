-- 📄 Queries SQL por Gráfico do Dashboard PRF
-- Cada query pode ser executada diretamente no SQL Server

-- 1. KPIs Principais
-- Total de acidentes, mortos, feridos e ilesos
SELECT 
  COUNT(*) AS total_acidentes,
  SUM(mortos) AS total_mortos,
  SUM(feridos_leves) + SUM(feridos_graves) AS total_feridos,
  SUM(ilesos) AS total_ilesos
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base;

-- 2. Evolução Temporal dos Acidentes (por mês/ano)
SELECT 
  YEAR(id_data_inversa) AS ano,
  MONTH(id_data_inversa) AS mes,
  COUNT(*) AS total_acidentes
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY YEAR(id_data_inversa), MONTH(id_data_inversa)
ORDER BY ano, mes;

-- 3. Heatmap: Acidentes por Hora e Dia da Semana
SELECT 
  horario,
  dia_semana,
  COUNT(*) AS total_acidentes
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY horario, dia_semana
ORDER BY dia_semana, horario;

-- 4. Distribuição por Gravidade
SELECT 
  CASE 
    WHEN mortos > 0 THEN 'Com mortos'
    WHEN feridos_graves > 0 THEN 'Com feridos graves'
    WHEN feridos_leves > 0 THEN 'Com feridos leves'
    ELSE 'Sem vítimas'
  END AS gravidade_acidente,
  COUNT(*) AS total
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY CASE 
    WHEN mortos > 0 THEN 'Com mortos'
    WHEN feridos_graves > 0 THEN 'Com feridos graves'
    WHEN feridos_leves > 0 THEN 'Com feridos leves'
    ELSE 'Sem vítimas'
  END;

-- 5. Distribuição por Fase do Dia
SELECT fase_dia, COUNT(*) AS total
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY fase_dia
ORDER BY total DESC;

-- 6. Top 10 Municípios com Mais Mortes
SELECT TOP 10 municipio, SUM(mortos) AS total_mortos
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY municipio
ORDER BY total_mortos DESC;

-- 7. Municípios com Mais Acidentes (Top 15)
SELECT TOP 15 municipio, COUNT(*) AS total_acidentes
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY municipio
ORDER BY total_acidentes DESC;

-- 8. Comparativo 2023 vs 2024 por Município
SELECT municipio, ano, COUNT(*) AS total_acidentes
FROM (
  SELECT municipio, YEAR(id_data_inversa) AS ano FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT municipio, YEAR(id_data_inversa) AS ano FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY municipio, ano
ORDER BY municipio, ano;

-- 9. Tipos de Acidentes Mais Fatais (taxa de letalidade)
SELECT tipo_acidente, 
  SUM(mortos) AS total_mortos, 
  COUNT(*) AS total_acidentes,
  CAST(SUM(mortos) AS FLOAT)/NULLIF(COUNT(*),0) AS taxa_letalidade
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY tipo_acidente
HAVING COUNT(*) >= 10
ORDER BY taxa_letalidade DESC;

-- 10. Faixa Etária Mais Envolvida
SELECT 
  CASE 
    WHEN idade BETWEEN 0 AND 17 THEN '0-17'
    WHEN idade BETWEEN 18 AND 24 THEN '18-24'
    WHEN idade BETWEEN 25 AND 34 THEN '25-34'
    WHEN idade BETWEEN 35 AND 44 THEN '35-44'
    WHEN idade BETWEEN 45 AND 59 THEN '45-59'
    WHEN idade >= 60 THEN '60+'
    ELSE 'Desconhecida' END AS faixa_etaria,
  COUNT(*) AS total
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY CASE 
    WHEN idade BETWEEN 0 AND 17 THEN '0-17'
    WHEN idade BETWEEN 18 AND 24 THEN '18-24'
    WHEN idade BETWEEN 25 AND 34 THEN '25-34'
    WHEN idade BETWEEN 35 AND 44 THEN '35-44'
    WHEN idade BETWEEN 45 AND 59 THEN '45-59'
    WHEN idade >= 60 THEN '60+'
    ELSE 'Desconhecida' END
ORDER BY total DESC;

-- 11. Veículos Mais Envolvidos (Top 10)
SELECT TOP 10 tipo_veiculo, COUNT(*) AS total
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY tipo_veiculo
ORDER BY total DESC;

-- 12. Causas de Acidente por Fase do Dia
SELECT fase_dia, causa_acidente, COUNT(*) AS total
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY fase_dia, causa_acidente
ORDER BY fase_dia, total DESC;

-- 13. Condição Meteorológica vs Tipo de Acidente
SELECT condicao_metereologica, tipo_acidente, COUNT(*) AS total
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY condicao_metereologica, tipo_acidente
ORDER BY condicao_metereologica, total DESC;

-- 14. Taxa de Mortalidade por Município (mínimo 50 acidentes)
SELECT municipio, 
  SUM(mortos) AS total_mortos, 
  COUNT(*) AS total_acidentes,
  (CAST(SUM(mortos) AS FLOAT)/NULLIF(COUNT(*),0))*100 AS taxa_mortalidade
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY municipio
HAVING COUNT(*) >= 50
ORDER BY taxa_mortalidade DESC;

-- 15. Acidentes por Estação do Ano e Tipo de Pista
SELECT 
  CASE 
    WHEN MONTH(id_data_inversa) IN (12,1,2) THEN 'Verão'
    WHEN MONTH(id_data_inversa) IN (3,4,5) THEN 'Outono'
    WHEN MONTH(id_data_inversa) IN (6,7,8) THEN 'Inverno'
    WHEN MONTH(id_data_inversa) IN (9,10,11) THEN 'Primavera'
    ELSE 'Desconhecida' END AS estacao,
  tipo_pista,
  COUNT(*) AS total
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY CASE 
    WHEN MONTH(id_data_inversa) IN (12,1,2) THEN 'Verão'
    WHEN MONTH(id_data_inversa) IN (3,4,5) THEN 'Outono'
    WHEN MONTH(id_data_inversa) IN (6,7,8) THEN 'Inverno'
    WHEN MONTH(id_data_inversa) IN (9,10,11) THEN 'Primavera'
    ELSE 'Desconhecida' END, tipo_pista
ORDER BY estacao, total DESC;

-- 16. Horários Mais Fatais
SELECT horario, SUM(mortos) AS total_mortos
FROM (
  SELECT * FROM Dados_2023 WHERE uf='PR'
  UNION ALL
  SELECT * FROM Dados_2024 WHERE uf='PR'
) AS base
GROUP BY horario
ORDER BY horario;
