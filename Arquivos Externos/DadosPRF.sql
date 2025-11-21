select * from Dados_2023;
select * from Dados_2024;
---------------------------------------------
SELECT
    (SELECT COUNT(DISTINCT id) FROM Dados_2023) +
    (SELECT COUNT(DISTINCT id) FROM Dados_2024) AS Total_Diferentes;
---------------------------------------------
SELECT COUNT(DISTINCT id_Uni) AS Total_Diferentes
FROM Dados_2023
SELECT COUNT(DISTINCT id_Uni) AS Total_Diferentes
FROM Dados_2024
SELECT
    (SELECT COUNT(DISTINCT id_Uni) FROM Dados_2023) +
    (SELECT COUNT(DISTINCT id_Uni) FROM Dados_2024) AS Total_Diferentes;
---------------------------------------------
SELECT id_Uni, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY  id_Uni
ORDER BY Dados DESC;
SELECT  id_Uni, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY  id_Uni
ORDER BY Dados DESC;
---------------------------------------------
SELECT id_data_inversa, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY  id_data_inversa
ORDER BY Dados DESC;
SELECT  id_data_inversa, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY  id_data_inversa
ORDER BY Dados DESC;
---------------------------------------------
SELECT dia_semana, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY dia_semana
ORDER BY Dados DESC;
SELECT dia_semana, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY dia_semana
ORDER BY Dados DESC;
---------------------------------------------
SELECT horario, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY horario
ORDER BY Dados DESC;
SELECT horario, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY horario
ORDER BY Dados DESC;
----------------------------------------------
SELECT br, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY br
ORDER BY Dados DESC;
SELECT br, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY br
ORDER BY Dados DESC;
----------------------------------------------
SELECT km, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY km
ORDER BY Dados DESC;
SELECT km, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY km
ORDER BY Dados DESC;
----------------------------------------------
SELECT  municipio, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY municipio
ORDER BY Dados DESC;
SELECT municipio, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY municipio
ORDER BY Dados DESC;
----------------------------------------------
SELECT causa_acidente, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY causa_acidente
ORDER BY Dados DESC;
SELECT causa_acidente, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY causa_acidente
ORDER BY Dados DESC;
----------------------------------------------
SELECT tipo_acidente, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY tipo_acidente
ORDER BY Dados DESC;
SELECT tipo_acidente, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY tipo_acidente
ORDER BY Dados DESC;
----------------------------------------------
SELECT causa_acidente, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY causa_acidente
ORDER BY Dados DESC;
SELECT causa_acidente, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY causa_acidente
ORDER BY Dados DESC;
----------------------------------------------
SELECT fase_dia, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY fase_dia
ORDER BY Dados DESC;
SELECT fase_dia, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY fase_dia
ORDER BY Dados DESC;
----------------------------------------------
SELECT condicao_metereologica, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY condicao_metereologica
ORDER BY Dados DESC;
SELECT condicao_metereologica, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY condicao_metereologica
ORDER BY Dados DESC;
----------------------------------------------
SELECT tipo_pista, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY tipo_pista
ORDER BY Dados DESC;
SELECT tipo_pista, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY tipo_pista
ORDER BY Dados DESC;
----------------------------------------------
SELECT tipo_veiculo, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY tipo_veiculo
ORDER BY Dados DESC;
SELECT tipo_veiculo, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY tipo_veiculo
ORDER BY Dados DESC;
----------------------------------------------
SELECT tipo_envolvido, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY tipo_envolvido
ORDER BY Dados DESC;
SELECT tipo_envolvido, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY tipo_envolvido
ORDER BY Dados DESC;
----------------------------------------------
SELECT estado_fisico, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY estado_fisico
ORDER BY Dados DESC;
SELECT estado_fisico, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY estado_fisico
ORDER BY Dados DESC;
----------------------------------------------
SELECT idade, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY idade
ORDER BY Dados DESC;
SELECT idade, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY idade
ORDER BY Dados DESC;
----------------------------------------------
SELECT sexo, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY sexo
ORDER BY Dados DESC;
SELECT sexo, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY sexo
ORDER BY Dados DESC;
----------------------------------------------
SELECT ilesos, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY ilesos
ORDER BY Dados DESC;
SELECT ilesos, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY ilesos
ORDER BY Dados DESC;
----------------------------------------------
SELECT feridos_leves, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY feridos_leves
ORDER BY Dados DESC;
SELECT feridos_leves, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY feridos_leves
ORDER BY Dados DESC;
----------------------------------------------
SELECT feridos_graves, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY feridos_graves
ORDER BY Dados DESC;
SELECT feridos_graves, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY feridos_graves
ORDER BY Dados DESC;
----------------------------------------------
SELECT mortos, COUNT(*) AS Dados
FROM Dados_2023
GROUP BY mortos
ORDER BY Dados DESC;
SELECT mortos, COUNT(*) AS Dados
FROM Dados_2024
GROUP BY mortos
ORDER BY Dados DESC;
----------------------------------------------
SELECT
    CASE 
        WHEN MONTH(id_data_inversa) IN (12, 1, 2) THEN 'Verão'
        WHEN MONTH(id_data_inversa) IN (3, 4, 5) THEN 'Outono'
        WHEN MONTH(id_data_inversa) IN (6, 7, 8) THEN 'Inverno'
        WHEN MONTH(id_data_inversa) IN (9, 10, 11) THEN 'Primavera'
    END AS Estacao,
    COUNT(*) AS Total_Acidentes
FROM (
    SELECT id_data_inversa FROM Dados_2023
    UNION ALL
    SELECT id_data_inversa FROM Dados_2024
) AS TodosDados
GROUP BY 
    CASE 
        WHEN MONTH(id_data_inversa) IN (12, 1, 2) THEN 'Verão'
        WHEN MONTH(id_data_inversa) IN (3, 4, 5) THEN 'Outono'
        WHEN MONTH(id_data_inversa) IN (6, 7, 8) THEN 'Inverno'
        WHEN MONTH(id_data_inversa) IN (9, 10, 11) THEN 'Primavera'
    END
ORDER BY Total_Acidentes DESC;
------------------
SELECT
    DATENAME(MONTH, id_data_inversa) AS Mes,
    COUNT(*) AS Total_Acidentes
FROM (
    SELECT id_data_inversa FROM Dados_2023
    UNION ALL
    SELECT id_data_inversa FROM Dados_2024
) AS TodosDados
GROUP BY DATENAME(MONTH, id_data_inversa), MONTH(id_data_inversa)
ORDER BY MONTH(id_data_inversa);
-----------------------------------------------------------
SELECT
    DATENAME(MONTH, id_data_inversa) AS Mes,
    COUNT(*) AS Total_Acidentes
FROM Dados_2023
GROUP BY DATENAME(MONTH, id_data_inversa), MONTH(id_data_inversa)
ORDER BY MONTH(id_data_inversa);
-----------------------------------------------------------
SELECT
    DATENAME(MONTH, id_data_inversa) AS Mes,
    COUNT(*) AS Total_Acidentes
FROM Dados_2024
GROUP BY DATENAME(MONTH, id_data_inversa), MONTH(id_data_inversa)
ORDER BY MONTH(id_data_inversa);
-----------------------------------------------------------------------
-- Ranking por ano
SELECT '2023' AS Ano, municipio, COUNT(*) AS TotalAcidentes
FROM Dados_2023
GROUP BY municipio
ORDER BY TotalAcidentes DESC;

SELECT '2024' AS Ano, municipio, COUNT(*) AS TotalAcidentes
FROM Dados_2024
GROUP BY municipio
ORDER BY TotalAcidentes DESC;
--------
SELECT
    COALESCE(a.municipio, b.municipio) AS Municipio,
    ISNULL(a.Total2023, 0) AS Acidentes2023,
    ISNULL(b.Total2024, 0) AS Acidentes2024
FROM (
    SELECT municipio, COUNT(*) AS Total2023
    FROM Dados_2023
    GROUP BY municipio
) a
FULL OUTER JOIN (
    SELECT municipio, COUNT(*) AS Total2024
    FROM Dados_2024
    GROUP BY municipio
) b ON a.municipio = b.municipio
ORDER BY (ISNULL(a.Total2023, 0) + ISNULL(b.Total2024, 0)) DESC;
----------------------------------------------------------------
SELECT
    municipio,
    SUM(TotalAcidentes) AS Total_Acidentes
FROM (
    SELECT municipio, COUNT(*) AS TotalAcidentes
    FROM Dados_2023
    GROUP BY municipio

    UNION ALL

    SELECT municipio, COUNT(*) AS TotalAcidentes
    FROM Dados_2024
    GROUP BY municipio
) AS Uniao
GROUP BY municipio
ORDER BY Total_Acidentes DESC;
-------------------------------------------------------
SELECT
    (SELECT COUNT(*) FROM Dados_2023) +
    (SELECT COUNT(*) FROM Dados_2024) AS Total_Acidentes;
--------------------------------------------------------------

;WITH base AS (
    SELECT
        CAST(id_data_inversa AS date)      AS data_inversa,
        horario, uf, br, km, municipio,
        causa_acidente, tipo_acidente, classificacao_acidente,
        fase_dia, sentido_via, condicao_metereologica, tipo_pista,
        tracado_via, regional, delegacia, uop,
        COALESCE(ilesos, 0)           AS ilesos,
        COALESCE(feridos_leves, 0)    AS feridos_leves,
        COALESCE(feridos_graves, 0)   AS feridos_graves,
        COALESCE(mortos, 0)           AS mortos
    FROM Dados_2023
    WHERE uf = 'PR'
    UNION ALL
    SELECT
        CAST(id_data_inversa AS date),
        horario, uf, br, km, municipio,
        causa_acidente, tipo_acidente, classificacao_acidente,
        fase_dia, sentido_via, condicao_metereologica, tipo_pista,
        tracado_via, regional, delegacia, uop,
        COALESCE(ilesos, 0),
        COALESCE(feridos_leves, 0),
        COALESCE(feridos_graves, 0),
        COALESCE(mortos, 0)
    FROM Dados_2024
    WHERE uf = 'PR'
),
acidentes AS (
    -- Agrega para 1 linha por ocorrência (usa as mesmas chaves do dashboard)
    SELECT
        data_inversa, horario, uf, br, km, municipio,
        causa_acidente, tipo_acidente, classificacao_acidente,
        fase_dia, sentido_via, condicao_metereologica, tipo_pista,
        tracado_via, regional, delegacia, uop,
        YEAR(data_inversa)                            AS ano,
        SUM(ilesos)                                   AS ilesos,
        SUM(feridos_leves)                            AS feridos_leves,
        SUM(feridos_graves)                           AS feridos_graves,
        SUM(mortos)                                   AS mortos
    FROM base
    GROUP BY
        data_inversa, horario, uf, br, km, municipio,
        causa_acidente, tipo_acidente, classificacao_acidente,
        fase_dia, sentido_via, condicao_metereologica, tipo_pista,
        tracado_via, regional, delegacia, uop
)
SELECT
    COUNT(*)                                               AS total_acidentes,
    SUM(mortos)                                            AS total_mortos,
    SUM(feridos_leves + feridos_graves)                   AS total_feridos,
    SUM(ilesos)                                            AS total_ilesos
FROM acidentes;
--------------------------------------------------------------------------------
;WITH base AS (
    SELECT
        CAST(id_data_inversa AS date) AS data_inversa,
        horario, uf, br, km, municipio,
        causa_acidente, tipo_acidente, classificacao_acidente,
        fase_dia, sentido_via, condicao_metereologica, tipo_pista,
        tracado_via, regional, delegacia, uop,
        COALESCE(ilesos, 0) AS ilesos,
        COALESCE(feridos_leves, 0) AS feridos_leves,
        COALESCE(feridos_graves, 0) AS feridos_graves,
        COALESCE(mortos, 0) AS mortos
    FROM Dados_2023
    WHERE uf = 'PR'
    UNION ALL
    SELECT
        CAST(id_data_inversa AS date),
        horario, uf, br, km, municipio,
        causa_acidente, tipo_acidente, classificacao_acidente,
        fase_dia, sentido_via, condicao_metereologica, tipo_pista,
        tracado_via, regional, delegacia, uop,
        COALESCE(ilesos, 0),
        COALESCE(feridos_leves, 0),
        COALESCE(feridos_graves, 0),
        COALESCE(mortos, 0)
    FROM Dados_2024
    WHERE uf = 'PR'
),
acidentes AS (
    SELECT
        data_inversa, horario, uf, br, km, municipio,
        causa_acidente, tipo_acidente, classificacao_acidente,
        fase_dia, sentido_via, condicao_metereologica, tipo_pista,
        tracado_via, regional, delegacia, uop,
        YEAR(data_inversa) AS ano,
        MAX(ilesos) AS ilesos,
        MAX(feridos_leves) AS feridos_leves,
        MAX(feridos_graves) AS feridos_graves,
        MAX(mortos) AS mortos
    FROM base
    GROUP BY
        data_inversa, horario, uf, br, km, municipio,
        causa_acidente, tipo_acidente, classificacao_acidente,
        fase_dia, sentido_via, condicao_metereologica, tipo_pista,
        tracado_via, regional, delegacia, uop
)
SELECT
    municipio,
    COUNT(*) AS total_ocorrencias,
    SUM(mortos) AS total_mortos,
    SUM(feridos_leves + feridos_graves) AS total_feridos,
    SUM(ilesos) AS total_ilesos
FROM acidentes
GROUP BY municipio
ORDER BY total_ocorrencias DESC;
---------------------------------------------------------

SELECT 
    CASE 
        WHEN tipo_veiculo IN ('caminhão', 'caminhão-trator') THEN 'Caminhão'
        ELSE tipo_veiculo
    END AS tipo_veiculo,
    COUNT(*) AS total
FROM dados_2023
GROUP BY 
    CASE 
        WHEN tipo_veiculo IN ('caminhão', 'caminhão-trator') THEN 'Caminhão'
        ELSE tipo_veiculo 
    END
ORDER BY total DESC;
----------------------------------------------------------------------------

SELECT 
    CASE 
        WHEN tipo_veiculo LIKE '%caminhão%' THEN 'Caminhão'
        ELSE tipo_veiculo
    END AS tipo_veiculo,
    COUNT(*) AS total
FROM (
    SELECT tipo_veiculo FROM dados_2023
    UNION ALL
    SELECT tipo_veiculo FROM dados_2024
) AS todos_dados
GROUP BY 
    CASE 
        WHEN tipo_veiculo LIKE '%caminhão%' THEN 'Caminhão'
        ELSE tipo_veiculo
    END
ORDER BY total DESC;

SELECT
    CASE 
        WHEN LOWER(LTRIM(RTRIM(tipo_veiculo))) LIKE '%caminhão%' THEN 'Caminhão'
        ELSE tipo_veiculo
    END AS tipo_veiculo,
    COUNT(*) AS total
FROM (
    SELECT tipo_veiculo FROM dados_2023
    UNION ALL
    SELECT tipo_veiculo FROM dados_2024
) AS todos_dados
GROUP BY 
    CASE 
        WHEN LOWER(LTRIM(RTRIM(tipo_veiculo))) LIKE '%caminhão%' THEN 'Caminhão'
        ELSE tipo_veiculo
    END
ORDER BY total DESC;