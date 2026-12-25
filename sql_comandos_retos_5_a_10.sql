--RETO 5 Clientes por encima de la media): Queremos identificar clientes de alto valor que además aceptaron el depósito a plazo--
SELECT
	age,
	job,
	education,
	balance
FROM campana_depositos
WHERE y = True AND balance > (SELECT(AVG(balance) FROM campana_depositos)
ORDER BY balance DESC
LIMIT 15

--RETO 6 Porcentaje de participación sobre el total del banco): El área de ALM quiere saber qué porcentaje del saldo total del banco (balance) concentra cada profesión (job)--
WITH saldo_por_job AS (
	SELECT 
		job,
		sum(balance) AS saldo_total
		FROM campana_depositos
		GROUP BY job)
SELECT 
	job,
	saldo_total,
	ROUND(100.0 * saldo_total / (SELECT SUM(saldo_total) FROM saldo_por_job), 2) AS pct_cartera
FROM saldo_por_job
ORDER BY pct_cartera DESC 

--RETO 7 El cliente más adinerado de cada profesión. Encuentra el registro con mayor balance dentro de cada profesion job--
WITH ranking AS (
	SELECT
		job,
		age,
		marital,
		balance,
		ROW_NUMBER() OVER (PARTITION BY job ORDER BY balance DESC) AS rn
		FROM campana_depositos)
SELECT 
	job,
	age,
	marital,
	balance
FROM ranking
WHERE rn = 1

--RETO 8 En banca queremos comprobar si los clientes con mayor liquidez contratan más depósitos a plazo que los clientes con saldo bajo --

WITH cuartiles AS (
    SELECT 
        balance,
        y,
        NTILE(4) OVER (ORDER BY balance ASC) AS cuartil_saldo
    FROM campana_depositos
)
SELECT 
    cuartil_saldo,
    MIN(balance) AS saldo_min,
    MAX(balance) AS saldo_max,
    ROUND(100.0 * SUM(CASE WHEN y = True THEN 1 ELSE 0 END) / COUNT(*), 2) AS conversion_pct
FROM cuartiles
GROUP BY cuartil_saldo
ORDER BY cuartil_saldo ASC;



--RETO 9 Comparar cada cliente contra el promedio de su propia profesión --

SELECT
    job,
    age,
    balance,
    ROUND(AVG(balance) OVER (PARTITION BY job), 2) AS promedio_job,
    balance - ROUND(AVG(balance) OVER (PARTITION BY job), 2) AS diferencia_versus_media 
FROM campana_depositos
WHERE y = True 
ORDER BY diferencia_versus_media DESC
LIMIT 10;

-- RETO 10 Top 3 clientes con mayor duración de llamada por nivel educativo. queremos ver los 3 contactos más largos (duration) dentro de cada nivel educativo (education) para auditar llamadas exitosas --

WITH top_llamadas AS (
    SELECT 
        education,
        job,
        age,
        duration,
        DENSE_RANK() OVER (PARTITION BY education ORDER BY duration DESC) AS rnk
    FROM campana_depositos
    WHERE y = True
)
SELECT 
    education,
    job,
    age,
    duration,
    rnk
FROM top_llamadas
WHERE rnk <= 3
ORDER BY education ASC, rnk ASC;	
	
	
	
	
	
	


	
	
	
	
	
	
	
	
		
		
		