-- RETO1 El equipo de Banca Privada (Affluent) busca clientes casados (marital = 'married') con estudios universitarios (education = 'tertiary') y un saldo (balance) mayor a 20000 EUR. Muestra age, job, balance y y, ordenados de mayor a menor balance, mostrando solo los 10 primeros (LIMIT 10).--
SELECT 
	age,
	job,
	balance,
	y 
FROM campana_depositos
WHERE marital = 'married' AND education = 'tertiary' AND balance > 20000
ORDER BY balance DESC
LIMIT 10


--RETO2 Queremos analizar qué profesiones (job) aportan más liquidez al banco. --
SELECT	
	job,
	COUNT(*) AS clientes,
	SUM(balance) AS total_saldo,
	ROUND(AVG(balance), 2) AS saldo_promedio
FROM campana_depositos 
GROUP BY job 
HAVING COUNT(*) > 1000
ORDER BY saldo_promedio DESC


--RETO3 En marketing bancario y ALM necesitamos saber qué porcentaje de clientes aceptó el depósito a plazo (y = True) según su nivel educativo (education).--
SELECT 
	education,
	ROUND((SUM(CASE 
		WHEN y = True THEN 1 ELSE 0 END))/COUNT(*)*100.0, 2) AS tasa_conversion_pct
FROM campana_depositos
GROUP BY education 

--RETO4 Estacionalidad de captacion. Agrupa por month para ver en qué meses del año se hicieron más contactos (COUNT(*)), cuál fue la duración promedio de llamada (ROUND(AVG(duration), 1)) y cuántos depósitos a plazo se cerraron (SUM(CASE WHEN y = True THEN 1 ELSE 0 END)), ordenado de mayor a menor cantidad de depósitos cerrados.--
SELECT 
	month,
	COUNT(*) AS total_contactos,
	ROUND(AVG(duration), 1) AS average_call_duration,
	SUM(CASE WHEN y = True THEN 1 ELSE 0 END) AS depositos_cerrados
FROM campana_depositos
GROUP BY month 
ORDER BY depositos_cerrados DESC
	
	
		
