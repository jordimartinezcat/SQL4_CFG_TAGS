import pyodbc

# Conexión a SQL Server
connection_string = (
    "DRIVER={SQL Server};"
    "SERVER=serversql4;"
    "DATABASE=Inet_extension;"
    "Trusted_Connection=yes;"
)

conn = pyodbc.connect(connection_string)
cursor = conn.cursor()

# Obtener información de las columnas
query = """
SELECT 
    COLUMN_NAME,
    DATA_TYPE,
    CHARACTER_MAXIMUM_LENGTH,
    IS_NULLABLE,
    COLUMN_DEFAULT
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'cfg_tags'
ORDER BY ORDINAL_POSITION
"""

cursor.execute(query)
columns = cursor.fetchall()

print("-- Esquema de la tabla cfg_tags en SQL Server")
print("\nCREATE TABLE ga_landing.ite_sql4_cfg_tags (")

column_definitions = []
for col in columns:
    col_name = col[0]
    data_type = col[1]
    max_length = col[2]
    is_nullable = col[3]
    default_value = col[4]

    # Mapear tipos de SQL Server a PostgreSQL
    pg_type = data_type
    if data_type in ["nvarchar", "varchar", "nchar", "char"]:
        if max_length == -1:
            pg_type = "TEXT"
        else:
            pg_type = f"VARCHAR({max_length})"
    elif data_type == "int":
        pg_type = "INTEGER"
    elif data_type == "bigint":
        pg_type = "BIGINT"
    elif data_type == "smallint":
        pg_type = "SMALLINT"
    elif data_type == "tinyint":
        pg_type = "SMALLINT"
    elif data_type == "bit":
        pg_type = "BOOLEAN"
    elif data_type == "decimal" or data_type == "numeric":
        pg_type = "NUMERIC"
    elif data_type == "float":
        pg_type = "DOUBLE PRECISION"
    elif data_type == "real":
        pg_type = "REAL"
    elif data_type == "datetime" or data_type == "datetime2":
        pg_type = "TIMESTAMP"
    elif data_type == "date":
        pg_type = "DATE"
    elif data_type == "time":
        pg_type = "TIME"
    elif data_type == "uniqueidentifier":
        pg_type = "UUID"
    elif data_type == "xml":
        pg_type = "XML"
    elif data_type == "money":
        pg_type = "NUMERIC(19,4)"

    nullable = "" if is_nullable == "YES" else " NOT NULL"

    column_definitions.append(f"    {col_name} {pg_type}{nullable}")

print(",\n".join(column_definitions))
print(");\n")

cursor.close()
conn.close()
