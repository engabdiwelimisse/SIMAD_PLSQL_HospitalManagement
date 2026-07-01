import oracledb

from config.database_config import *


pool = oracledb.create_pool(
    user=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    service_name=DB_SERVICE,
    min=2,
    max=5,
    increment=1
)