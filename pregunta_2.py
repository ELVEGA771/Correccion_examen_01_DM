import time
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError

def export_data_with_chunking_and_retries(*args, **kwargs):
    # Asumimos una URL ficticia de donde extraes los datos originales
    source_db_url = "postgresql+psycopg2://usuario:password@host_origen:5432/megaline_db"
    
    # 2. URL DE DESTINO (Tu Data Warehouse local)
    target_db_url = "postgresql+psycopg2://postgres:postgres@warehouse:5432/postgres" 
    
    # Variables de configuración para este run
    query = "SELECT * FROM megaline_users" 
    table_name = "stg_users" # Nombre de la tabla destino en tu Postgres
    chunk_size = 10000
    max_retries = 3

    # Motores de SQLAlchemy
    source_engine = create_engine(source_db_url)
    target_engine = create_engine(target_db_url)

    retries = 0
    
    while retries < max_retries:
        try:
            print(f"Iniciando extracción e inserción. Intento {retries + 1} de {max_retries}...")
            
            chunk_iterator = pd.read_sql(query, source_engine, chunksize=chunk_size)
            
            for i, chunk in enumerate(chunk_iterator):
                chunk.to_sql(
                    name=table_name,
                    con=target_engine,
                    if_exists='append',
                    index=False
                )
                
                print(f"Insertado chunk {i+1} con {len(chunk)} registros en la tabla {table_name}.")
            
            print(f"Carga completa y exitosa para la tabla {table_name}.")
            return True

        except OperationalError as e:
            retries += 1
            print(f"Error de conexión en origen o destino. Reintentando en 5 segundos... Detalles: {e}")
            time.sleep(5)
            
    print(f"Fallo definitivo para {table_name} tras agotar los {max_retries} reintentos.")
    raise Exception("El pipeline falló por problemas de conexión a la base de datos.")