---1. Acidentes por dia da semana x fase do dia
SELECT 
    dia_semana,
    fase_dia,
    COUNT(*) AS Total_Acidentes
FROM (
    SELECT dia_semana, fase_dia FROM Dados_2023
    UNION ALL
    SELECT dia_semana, fase_dia FROM Dados_2024
) AS Todos
GROUP BY dia_semana, fase_dia
ORDER BY Total_Acidentes desc;
--------------------------------------------
---2. Acidentes ao longo do tempo (série temporal mensal)
SELECT
    YEAR(id_data_inversa) AS Ano,
    MONTH(id_data_inversa) AS MesNumero,
    DATENAME(MONTH, id_data_inversa) AS MesNome,
    COUNT(*) AS Total_Acidentes
FROM (
    SELECT id_data_inversa FROM Dados_2023
    UNION ALL
    SELECT id_data_inversa FROM Dados_2024
) AS Uniao
GROUP BY YEAR(id_data_inversa), MONTH(id_data_inversa), DATENAME(MONTH, id_data_inversa)
ORDER BY Ano, MesNumero;
---------------------------------------------------------------------------
---3. Top 10 municípios com mais mortes
SELECT TOP 10
    municipio,
    SUM(mortos) AS Total_Mortos
FROM (
    SELECT municipio, mortos FROM Dados_2023
    UNION ALL
    SELECT municipio, mortos FROM Dados_2024
) AS Todos
GROUP BY municipio
ORDER BY Total_Mortos DESC;
-------------------------------------------------------------------------------	
---4. Relação entre condição meteorológica e tipo de acidente
SELECT 
    condicao_metereologica,
    tipo_acidente,
    COUNT(*) AS Total
FROM (
    SELECT condicao_metereologica, tipo_acidente FROM Dados_2023
    UNION ALL
    SELECT condicao_metereologica, tipo_acidente FROM Dados_2024
) AS Base
GROUP BY condicao_metereologica, tipo_acidente
ORDER BY condicao_metereologica, Total DESC;
---------------------------------------------------------------
---5. Distribuição horária dos acidentes
SELECT 
    DATEPART(HOUR, horario) AS Hora,
    COUNT(*) AS Total_Acidentes
FROM (
    SELECT horario FROM Dados_2023
    UNION ALL
    SELECT horario FROM Dados_2024
) AS Todos
GROUP BY DATEPART(HOUR, horario)
ORDER BY Hora;
--------------------------------------------------------------------------------
---6. Tipos de pista com mais mortos
SELECT 
    tipo_pista,
    SUM(mortos) AS Total_Mortos,
    COUNT(*) AS Total_Acidentes,
    CAST(SUM(mortos) * 100.0 / COUNT(*) AS DECIMAL(5,2)) AS Percentual_Mortalidade
FROM (
    SELECT tipo_pista, mortos FROM Dados_2023
    UNION ALL
    SELECT tipo_pista, mortos FROM Dados_2024
) AS Base
GROUP BY tipo_pista
ORDER BY Percentual_Mortalidade DESC;
------------------------------------------------------------------------------------------	
---7. Faixa etária mais envolvida em acidentes
SELECT 
    CASE 
        WHEN idade BETWEEN 0 AND 17 THEN '0-17'
        WHEN idade BETWEEN 18 AND 25 THEN '18-25'
        WHEN idade BETWEEN 26 AND 35 THEN '26-35'
        WHEN idade BETWEEN 36 AND 50 THEN '36-50'
        WHEN idade BETWEEN 51 AND 65 THEN '51-65'
        ELSE '66+' 
    END AS Faixa_Etaria,
    COUNT(*) AS Total_Envolvidos
FROM (
    SELECT idade FROM Dados_2023
    UNION ALL
    SELECT idade FROM Dados_2024
) AS Base
GROUP BY 
    CASE 
        WHEN idade BETWEEN 0 AND 17 THEN '0-17'
        WHEN idade BETWEEN 18 AND 25 THEN '18-25'
        WHEN idade BETWEEN 26 AND 35 THEN '26-35'
        WHEN idade BETWEEN 36 AND 50 THEN '36-50'
        WHEN idade BETWEEN 51 AND 65 THEN '51-65'
        ELSE '66+' 
    END
ORDER BY Total_Envolvidos DESC;
-------------------------------------------------------------------
---8. Tipos de acidentes mais fatais
SELECT 
    tipo_acidente,
    COUNT(*) AS Total_Acidentes,
    SUM(mortos) AS Total_Mortos,
    CAST(SUM(mortos) * 100.0 / COUNT(*) AS DECIMAL(5,2)) AS Taxa_Fatalidade
FROM (
    SELECT tipo_acidente, mortos FROM Dados_2023
    UNION ALL
    SELECT tipo_acidente, mortos FROM Dados_2024
) AS Base
GROUP BY tipo_acidente
ORDER BY Taxa_Fatalidade DESC;
--------------------------------------------------------------------
---9. Comparativo entre 2023 e 2024
SELECT 
    COALESCE(a.municipio, b.municipio) AS Municipio,
    ISNULL(a.Total2023, 0) AS Acidentes2023,
    ISNULL(b.Total2024, 0) AS Acidentes2024,
    CASE 
        WHEN ISNULL(a.Total2023, 0) = 0 THEN NULL
        ELSE CAST((ISNULL(b.Total2024, 0) - ISNULL(a.Total2023, 0)) * 100.0 / a.Total2023 AS DECIMAL(6,2))
    END AS Variacao_Percentual
FROM (
    SELECT municipio, COUNT(*) AS Total2023
    FROM Dados_2023
    GROUP BY municipio
) a
FULL JOIN (
    SELECT municipio, COUNT(*) AS Total2024
    FROM Dados_2024
    GROUP BY municipio
) b ON a.municipio = b.municipio
ORDER BY Variacao_Percentual DESC;
-----------------------------------------------------------------
--10. Indicadores gerais de severidade
SELECT
    SUM(mortos) AS Total_Mortos,
    SUM(feridos_graves) AS Total_Graves,
    SUM(feridos_leves) AS Total_Leves,
    SUM(ilesos) AS Total_Ilesos,
    COUNT(*) AS Total_Acidentes,
    CAST(SUM(mortos) * 100.0 / COUNT(*) AS DECIMAL(5,2)) AS Taxa_Mortalidade
FROM (
    SELECT mortos, feridos_graves, feridos_leves, ilesos FROM Dados_2023
    UNION ALL
    SELECT mortos, feridos_graves, feridos_leves, ilesos FROM Dados_2024
) AS Base;
------------------------------------------------------------------------------------
--11Evolução diária dos acidentes com média móvel (para gráfico de linha suave)
SELECT
    CAST(id_data_inversa AS DATE) AS Data,
    COUNT(*) AS Total_Acidentes,
    AVG(COUNT(*)) OVER (ORDER BY CAST(id_data_inversa AS DATE)
                        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS Media_Movel_7_Dias
FROM (
    SELECT id_data_inversa FROM Dados_2023
    UNION ALL
    SELECT id_data_inversa FROM Dados_2024
) AS Todos
GROUP BY CAST(id_data_inversa AS DATE)
ORDER BY Data;
----------------------------------------------------------------
--12Comparativo entre finais de semana e dias úteis
SELECT 
    CASE 
        WHEN DATEPART(WEEKDAY, id_data_inversa) IN (1,7) THEN 'Fim de Semana'
        ELSE 'Dia Útil'
    END AS Tipo_Dia,
    COUNT(*) AS Total_Acidentes
FROM (
    SELECT id_data_inversa FROM Dados_2023
    UNION ALL
    SELECT id_data_inversa FROM Dados_2024
) AS Base
GROUP BY CASE 
        WHEN DATEPART(WEEKDAY, id_data_inversa) IN (1,7) THEN 'Fim de Semana'
        ELSE 'Dia Útil'
    END;

----------------------------------------------------------------
--13Acidentes por estação e tipo de pista
SELECT
    CASE 
        WHEN MONTH(id_data_inversa) IN (12,1,2) THEN 'Verão'
        WHEN MONTH(id_data_inversa) IN (3,4,5) THEN 'Outono'
        WHEN MONTH(id_data_inversa) IN (6,7,8) THEN 'Inverno'
        ELSE 'Primavera'
    END AS Estacao,
    tipo_pista,
    COUNT(*) AS Total
FROM (
    SELECT id_data_inversa, tipo_pista FROM Dados_2023
    UNION ALL
    SELECT id_data_inversa, tipo_pista FROM Dados_2024
) AS Base
GROUP BY 
    CASE 
        WHEN MONTH(id_data_inversa) IN (12,1,2) THEN 'Verão'
        WHEN MONTH(id_data_inversa) IN (3,4,5) THEN 'Outono'
        WHEN MONTH(id_data_inversa) IN (6,7,8) THEN 'Inverno'
        ELSE 'Primavera'
    END,
    tipo_pista
ORDER BY Estacao, Total DESC;

----------------------------------------------------------------
--14Taxa de mortalidade por município
SELECT 
    municipio,
    COUNT(*) AS Total_Acidentes,
    SUM(mortos) AS Total_Mortos,
    CAST(SUM(mortos) * 100.0 / COUNT(*) AS DECIMAL(5,2)) AS Taxa_Mortalidade
FROM (
    SELECT municipio, mortos FROM Dados_2023
    UNION ALL
    SELECT municipio, mortos FROM Dados_2024
) AS Base
GROUP BY municipio
HAVING COUNT(*) > 50
ORDER BY Taxa_Mortalidade DESC;
----------------------------------------------------------------
--15Horários mais fatais (comparação)
SELECT 
    DATEPART(HOUR, horario) AS Hora,
    SUM(mortos) AS Total_Mortos
FROM (
    SELECT horario, mortos FROM Dados_2023
    UNION ALL
    SELECT horario, mortos FROM Dados_2024
) AS Base
GROUP BY DATEPART(HOUR, horario)
ORDER BY Hora;

----------------------------------------------------------------
--16Relação entre tipo de acidente e gravidade média
SELECT 
    tipo_acidente,
    AVG(mortos) AS Media_Mortos,
    AVG(feridos_graves + feridos_leves) AS Media_Feridos
FROM (
    SELECT tipo_acidente, mortos, feridos_graves, feridos_leves FROM Dados_2023
    UNION ALL
    SELECT tipo_acidente, mortos, feridos_graves, feridos_leves FROM Dados_2024
) AS Base
GROUP BY tipo_acidente
ORDER BY Media_Mortos DESC;

----------------------------------------------------------------
--17BRs com maior número de acidentes
SELECT 
    br,
    COUNT(*) AS Total_Acidentes,
    SUM(mortos) AS Total_Mortos
FROM (
    SELECT br, mortos FROM Dados_2023
    UNION ALL
    SELECT br, mortos FROM Dados_2024
) AS Base
GROUP BY br
ORDER BY Total_Acidentes DESC;

----------------------------------------------------------------
--18Acidentes por UF
SELECT 
    uf,
    COUNT(*) AS Total_Acidentes,
    SUM(mortos) AS Total_Mortos
FROM (
    SELECT uf, mortos FROM Dados_2023
    UNION ALL
    SELECT uf, mortos FROM Dados_2024
) AS Base
GROUP BY uf;

----------------------------------------------------------------
--19Municípios com mais feridos graves
SELECT TOP 10
    municipio,
    SUM(feridos_graves) AS Total_Graves
FROM (
    SELECT municipio, feridos_graves FROM Dados_2023
    UNION ALL
    SELECT municipio, feridos_graves FROM Dados_2024
) AS Base
GROUP BY municipio
ORDER BY Total_Graves DESC;

----------------------------------------------------------------
--20Tipos de veículos mais comuns em acidentes fatais
SELECT 
    tipo_veiculo,
    COUNT(*) AS Total_Acidentes,
    SUM(mortos) AS Total_Mortos,
    CAST(SUM(mortos) * 100.0 / COUNT(*) AS DECIMAL(5,2)) AS Taxa_Fatalidade
FROM (
    SELECT tipo_veiculo, mortos FROM Dados_2023
    UNION ALL
    SELECT tipo_veiculo, mortos FROM Dados_2024
) AS Base
GROUP BY tipo_veiculo
ORDER BY Taxa_Fatalidade DESC;

----------------------------------------------------------------
--21 Distribuição por sexo e tipo de envolvido
SELECT 
    tipo_envolvido,
    sexo,
    COUNT(*) AS Total
FROM (
    SELECT tipo_envolvido, sexo FROM Dados_2023
    UNION ALL
    SELECT tipo_envolvido, sexo FROM Dados_2024
) AS Base
GROUP BY tipo_envolvido, sexo;

----------------------------------------------------------------
---22Idade média por tipo de envolvido
SELECT 
    tipo_envolvido,
    AVG(idade) AS Idade_Media
FROM (
    SELECT tipo_envolvido, idade FROM Dados_2023
    UNION ALL
    SELECT tipo_envolvido, idade FROM Dados_2024
) AS Base
GROUP BY tipo_envolvido
ORDER BY Idade_Media DESC;


----------------------------------------------------------------
--23Causas de acidente por período do dia
SELECT 
    fase_dia,
    causa_acidente,
    COUNT(*) AS Total
FROM (
    SELECT fase_dia, causa_acidente FROM Dados_2023
    UNION ALL
    SELECT fase_dia, causa_acidente FROM Dados_2024
) AS Base
GROUP BY fase_dia, causa_acidente
ORDER BY fase_dia, Total DESC;

----------------------------------------------------------------
--24Relação entre condição da via e cond. meteorológica
SELECT 
    condicao_metereologica,
    tipo_pista,
    COUNT(*) AS Total
FROM (
    SELECT condicao_metereologica, tipo_pista FROM Dados_2023
    UNION ALL
    SELECT condicao_metereologica, tipo_pista FROM Dados_2024
) AS Base
GROUP BY condicao_metereologica, tipo_pista
ORDER BY condicao_metereologica, Total DESC;

----------------------------------------------------------------
--25Classificação do acidente × tipo de pista × mortalidade
SELECT 
    classificacao_acidente,
    tipo_pista,
    SUM(mortos) AS Total_Mortos,
    COUNT(*) AS Total_Acidentes,
    CAST(SUM(mortos) * 100.0 / COUNT(*) AS DECIMAL(5,2)) AS Taxa_Mortalidade
FROM (
    SELECT classificacao_acidente, tipo_pista, mortos FROM Dados_2023
    UNION ALL
    SELECT classificacao_acidente, tipo_pista, mortos FROM Dados_2024
) AS Base
GROUP BY classificacao_acidente, tipo_pista
ORDER BY Taxa_Mortalidade DESC;
--------------
SELECT
    classificacao_acidente,
    tipo_pista,
    DATEPART(MONTH, id_data_inversa) AS Mes,
    SUM(mortos) AS Total_Mortos,
    COUNT(*) AS Total_Acidentes,
    CAST(SUM(mortos) * 100.0 / COUNT(*) AS DECIMAL(5,2)) AS Taxa_Mortalidade
FROM (
    SELECT classificacao_acidente, tipo_pista, mortos, id_data_inversa FROM Dados_2023
    UNION ALL
    SELECT classificacao_acidente, tipo_pista, mortos, id_data_inversa FROM Dados_2024
) AS Base
WHERE classificacao_acidente = 'Com Vítimas Fatais'
GROUP BY classificacao_acidente, tipo_pista, DATEPART(MONTH, id_data_inversa)
ORDER BY Mes DESC;

