import duckdb

con = duckdb.connect("term_deposits.db")

query_a = """
    SELECT 
	age,
	job,
	balance,
	y 
FROM campana_depositos
WHERE marital = 'married' AND education = 'tertiary' AND balance > 20000
ORDER BY balance DESC
LIMIT 10;
"""

query_b = """
SELECT	
	job,
	COUNT(*) AS clientes,
	SUM(balance) AS total_saldo,
	ROUND(AVG(balance), 2) AS saldo_promedio
FROM campana_depositos 
GROUP BY job 
HAVING COUNT(*) > 1000
ORDER BY saldo_promedio DESC;
"""

query_c = """
SELECT 
	education,
	ROUND((SUM(CASE 
		WHEN y = True THEN 1 ELSE 0 END))/COUNT(*)*100.0, 2) AS tasa_conversion_pct
FROM campana_depositos
GROUP BY education;
"""

query_d = """
SELECT 
	month,
	COUNT(*) AS total_contactos,
	ROUND(AVG(duration), 1) AS average_call_duration,
	SUM(CASE WHEN y = True THEN 1 ELSE 0 END) AS depositos_cerrados
FROM campana_depositos
GROUP BY month 
ORDER BY depositos_cerrados DESC
"""

query_e = """
SELECT
	age,
	job,
	education,
	balance
FROM campana_depositos
WHERE y = True AND balance > (SELECT AVG(balance) FROM campana_depositos)
ORDER BY balance DESC
LIMIT 15
"""

query_f = """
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
"""

query_g = """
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
"""

query_h = """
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
"""

query_i = """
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
"""

query_j = """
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
"""



print("--- RETO 1 ---")
print(con.execute(query_a).df())

print("\n--- RETO 2 ---")
print(con.execute(query_b).df())

print("\n--- RETO 3 ---")
print(con.execute(query_c).df())

print("\n--- RETO 4 ---")
print(con.execute(query_d).df())

print("--- RETO 5 ---")
print(con.execute(query_e).df())

print("\n--- RETO 6 ---")
print(con.execute(query_f).df())

print("\n--- RETO 7 ---")
print(con.execute(query_g).df())

print("\n--- RETO 8 ---")
print(con.execute(query_h).df())

print("\n--- RETO 9 ---")
print(con.execute(query_i).df()) 

print("\n--- RETO 10 ---")
print(con.execute(query_j).df())

con.close()

