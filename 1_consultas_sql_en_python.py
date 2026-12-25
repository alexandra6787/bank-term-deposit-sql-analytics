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
print("--- RETO 1 ---")
print(con.execute(query_a).df())

print("\n--- RETO 2 ---")
print(con.execute(query_b).df())

print("\n--- RETO 3 ---")
print(con.execute(query_c).df())

print("\n--- RETO 4 ---")
print(con.execute(query_d).df())

con.close()
