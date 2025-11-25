import psycopg2
import pyodbc
from psycopg2 import sql
from psycopg2.extras import execute_values


def sync_tables():
    """
    Lee todos los registros de cfg_tags (origen) y los replica en ite_sql4_cfg_tags (destino).
    Primero borra todos los registros del destino.
    """

    # Configuración de conexión a SQL Server (ORIGEN)
    mssql_config = {
        "server": "serversql4",
        "database": "Inet_extension",
        "driver": "{SQL Server}",
    }

    # Configuración de conexión a PostgreSQL (DESTINO)
    pg_config = {
        "host": "40.85.79.213",
        "port": 5432,
        "database": "goaigua_data",
        "user": "ga_nifisagecad",
        "password": "UbU8APdhoFxv6",
    }

    conn_mssql = None
    conn_pg = None
    cursor_mssql = None
    cursor_pg = None

    try:
        # Conectar a SQL Server (ORIGEN)
        print("Conectando a SQL Server (ORIGEN)...")
        connection_string = (
            f"DRIVER={mssql_config['driver']};"
            f"SERVER={mssql_config['server']};"
            f"DATABASE={mssql_config['database']};"
            "Trusted_Connection=yes;"
        )
        conn_mssql = pyodbc.connect(connection_string)
        cursor_mssql = conn_mssql.cursor()
        print("Conectado a SQL Server (ORIGEN)")

        # Leer todos los registros de la tabla origen
        print("Leyendo registros de cfg_tags desde SQL Server...")
        cursor_mssql.execute("SELECT * FROM cfg_tags")
        rows = cursor_mssql.fetchall()

        # Obtener los nombres de las columnas en minúsculas
        column_names = [column[0].lower() for column in cursor_mssql.description]

        print(f"Se encontraron {len(rows)} registros en cfg_tags")

        # Conectar a PostgreSQL (DESTINO)
        print("Conectando a PostgreSQL (DESTINO)...")
        conn_pg = psycopg2.connect(**pg_config)
        cursor_pg = conn_pg.cursor()
        print("Conectado a PostgreSQL (DESTINO)")

        # Borrar todos los registros de la tabla destino
        print("Borrando registros de ite_sql4_cfg_tags en PostgreSQL...")
        cursor_pg.execute("DELETE FROM ga_landing.ite_sql4_cfg_tags")
        deleted_count = cursor_pg.rowcount
        print(f"Se borraron {deleted_count} registros de ite_sql4_cfg_tags")

        # Insertar los registros en la tabla destino
        if rows:
            print("Insertando registros en ite_sql4_cfg_tags en PostgreSQL...")

            # Convertir las filas de pyodbc.Row a tuplas
            rows_data = [tuple(row) for row in rows]

            # Construir la consulta INSERT usando execute_values (mucho más rápido)
            columns_str = ", ".join(column_names)
            insert_query = (
                f"INSERT INTO ga_landing.ite_sql4_cfg_tags ({columns_str}) VALUES %s"
            )

            # Insertar todos los registros de una vez usando execute_values
            execute_values(cursor_pg, insert_query, rows_data, page_size=5000)

            print(f"Se insertaron {len(rows_data)} registros en ite_sql4_cfg_tags")

        # Confirmar los cambios en PostgreSQL
        conn_pg.commit()
        print("Sincronización completada exitosamente")

    except pyodbc.Error as e:
        print(f"Error de SQL Server: {e}")
    except psycopg2.Error as e:
        print(f"Error de PostgreSQL: {e}")
        if conn_pg:
            conn_pg.rollback()
    except Exception as e:
        print(f"Error inesperado: {e}")
        if conn_pg:
            conn_pg.rollback()
    finally:
        # Cerrar las conexiones
        if cursor_mssql:
            cursor_mssql.close()
        if conn_mssql:
            conn_mssql.close()
        if cursor_pg:
            cursor_pg.close()
        if conn_pg:
            conn_pg.close()
        print("Conexiones cerradas")


if __name__ == "__main__":
    sync_tables()
