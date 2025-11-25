# SQL4 CFG Tags Sync

Script de Python para sincronizar la tabla `cfg_tags` desde SQL Server hacia PostgreSQL.

## Descripción

Este script automatiza la sincronización de datos entre dos bases de datos:
- **Origen**: SQL Server (tabla `cfg_tags` en base de datos `Inet_extension`)
- **Destino**: PostgreSQL (tabla `ga_landing.ite_sql4_cfg_tags`)

El script realiza una sincronización completa eliminando primero todos los registros de destino y luego insertando todos los registros desde el origen.

## Requisitos Previos

- Python 3.12+
- ODBC Driver for SQL Server instalado en Windows
- Acceso a SQL Server con autenticación de Windows
- Acceso a PostgreSQL con credenciales

## Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/tu-usuario/SQL4_CFG_TAGS.git
cd SQL4_CFG_TAGS
```

2. Crear entorno virtual:
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

## Configuración

Edita el archivo `sync_cfg_tags.py` y actualiza las configuraciones de conexión:

### SQL Server (Origen)
```python
mssql_config = {
    "server": "tu_servidor",
    "database": "tu_base_de_datos",
    "driver": "{SQL Server}",
}
```
Usa autenticación de Windows (`Trusted_Connection=yes`)

### PostgreSQL (Destino)
```python
pg_config = {
    "host": "tu_host",
    "port": 5432,
    "database": "tu_base_de_datos",
    "user": "tu_usuario",
    "password": "tu_contraseña",
}
```

## Uso

```bash
python sync_cfg_tags.py
```

### Salida esperada:
```
Conectando a SQL Server (ORIGEN)...
Conectado a SQL Server (ORIGEN)
Leyendo registros de cfg_tags desde SQL Server...
Se encontraron 71909 registros en cfg_tags
Conectando a PostgreSQL (DESTINO)...
Conectado a PostgreSQL (DESTINO)
Borrando registros de ite_sql4_cfg_tags en PostgreSQL...
Se borraron 71909 registros de ite_sql4_cfg_tags
Insertando registros en ite_sql4_cfg_tags en PostgreSQL...
Se insertaron 71909 registros en ite_sql4_cfg_tags
Sincronización completada exitosamente
Conexiones cerradas
```

## Estructura del Proyecto

```
.
├── sync_cfg_tags.py      # Script principal de sincronización
├── get_schema.py         # Utilidad para obtener el esquema de la tabla
├── requirements.txt      # Dependencias del proyecto
└── README.md            # Documentación
```

## Schema de la Tabla

Para crear la tabla destino en PostgreSQL:

```sql
CREATE TABLE ga_landing.ite_sql4_cfg_tags (
    idtag INTEGER NOT NULL,
    tag VARCHAR(80),
    idtagtip SMALLINT,
    eng_unit VARCHAR(12),
    eng_zero REAL,
    eng_full REAL,
    desctag VARCHAR(255),
    tagold VARCHAR(80),
    dataalta TIMESTAMP,
    databaixa TIMESTAMP,
    idinsttip SMALLINT,
    idpare INTEGER,
    per10 BOOLEAN,
    aporta BOOLEAN,
    xarxa BOOLEAN,
    fictici BOOLEAN,
    limminq REAL,
    limmaxq REAL,
    ultacces TIMESTAMP
);
```

## Características

- ✅ Conexión a SQL Server con autenticación de Windows
- ✅ Conexión a PostgreSQL con usuario/contraseña
- ✅ Sincronización completa (DELETE + INSERT)
- ✅ Inserción optimizada usando `execute_values` (5000 registros por página)
- ✅ Manejo de errores y rollback automático
- ✅ Cierre seguro de conexiones

## Dependencias

- `psycopg2-binary==2.9.9` - Driver PostgreSQL
- `pyodbc==5.0.1` - Driver ODBC para SQL Server

## Notas

- El script utiliza `execute_values` de psycopg2 para optimizar la inserción masiva de datos
- Los nombres de columnas se convierten automáticamente a minúsculas para compatibilidad con PostgreSQL
- Todas las operaciones se ejecutan dentro de una transacción para garantizar consistencia

## Licencia

MIT
