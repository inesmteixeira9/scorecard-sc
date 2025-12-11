import logging
import json
import pandas as pd
import pyodbc
import urllib
import sqlalchemy as db
from predict import get_predict

logger = logging.getLogger()
logger.setLevel('INFO')
#
#Endpoint should be called with the model_name and external_id as a parameter
#
def run_model(event, context):

    try:
        model_name = event['queryStringParameters'].get('model_name')
        start_date = event['queryStringParameters'].get('start_date')
        end_date = event['queryStringParameters'].get('end_date')
            
        logger.info(f"Starting model {model_name} for dtCarregamento between {start_date} and {end_date}")
        ## O vosso modelo corre aqui
        model_response = get_batch_predict(start_date, end_date)
        ##   

        logger.info(f"Ending model {model_name} for dtCarregamento between {start_date} and {end_date}")
        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({"modelID": model_name,
                                "start_date": start_date, "end_date": end_date, 
                                "Result": model_response.to_json(orient='records')})
        }

    except RuntimeError as e:
        logger.error(f"Error: error {str(e)}")
        return {
            'statusCode': 400,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'message': str(e)})
        }


def get_batch_predict(start_date, end_date):
    """Generates prediction

    Args:
        externalID (_type_): _description_
        resIN (_type_): _description_
    """
    with open('dev/batch_test/batch_data_gathering.sql', 'r', encoding='utf-8') as f:
        qry_univ = f.read()
    
    params = [start_date, end_date]
    sql_config = {
        "_db_server" : "CBLORLAS",
        "_database" : "dc_agmr",
        "_pyodbc_driver" : "SQL Server Native Client 11.0"
    }

    # DB Connection and Data Extraction
    try:
        cursor = connect_to_sandbox(sql_config)
        logger.info("Executing query...")

        cursor.execute(qry_univ, params)
        rows = cursor.fetchall()
    except Exception as e:
        logger.error(f"Couldn't extract input data from sandbox. Exception: {e}")
        exit()
    
    # # Get column names from cursor description
    columns = [column[0] for column in cursor.description]
    df = pd.DataFrame.from_records(rows, columns=columns)

    for row, resIN in df.iterrows():
        resIN = get_predict(str(df.loc[row, 'ExternalID']), resIN.to_dict())
        df.at[row, 'scoreML'] = resIN['scoreML']
        
    from datetime import datetime
    now = datetime.now()
    df[['OrderID', 'scoreML']].to_csv(f"dev/batch_test/test_{now.strftime('%Y-%m-%d_%H-%M-%S')}.csv")

    return df

def connect_to_sandbox(sql_config, lib='pyodbc'):
    
    logger.info("Connecting to sandbox...")
    
    conn_str = (
        'Driver={' + sql_config['_pyodbc_driver'] + '};'
        'Server=' + sql_config['_db_server'] + ';'
        'Database='+ sql_config['_database'] +';'
        'Trusted_Connection=yes;'
    )
    
    if lib == 'urllib':
        params = urllib.parse.quote_plus("DRIVER={SQL Server Native Client 11.0};"
                                "SERVER=cblorlas;"
                                "DATABASE=DARC;"
                                "Trusted_Connection=yes;")
        params = urllib.parse.quote_plus(conn_str)
        return db.create_engine("mssql+pyodbc:///?odbc_connect={}".format(params))
    
    else:
        cnxn = pyodbc.connect(conn_str)
        return cnxn.cursor()