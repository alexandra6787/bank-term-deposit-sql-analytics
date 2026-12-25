import duckdb

con = duckdb.connect("term_deposits.db")
con.execute("CREATE OR REPLACE TABLE campana_depositos AS SELECT * FROM read_csv_auto('data/train.csv');")

print("--- Estructura de la tabla ---")
print(con.execute("DESCRIBE campana_depositos;").df())

print("\n--- Primeras 5 filas ---")
print(con.execute("SELECT * FROM campana_depositos LIMIT 5;").df())
con.close()
