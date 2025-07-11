import predict
from decimal import Decimal
import logging
import os
import json
from decimal import Decimal
from dotenv import load_dotenv
import pprint

load_dotenv()
debug_str = os.getenv('DEBUG', 'False')  # Provide a default if not set
debug_mode = debug_str.lower() in ('true', '1', 'yes', 'on')

testing_logger = logging.getLogger()

if debug_mode:
    # Enable logs for scorecard-tools
    logging.basicConfig(level=logging.DEBUG, format='%(name)s - %(levelname)s - %(message)s')
    logging.getLogger('scorecard_tools').setLevel(logging.DEBUG)

 
if __name__ == '__main__':
    try:
        event = {
            'queryStringParameters': {
                'model_name': 'sc',
                'external_id': '10004305943'
            },
            'body': {
                'OrderID': '2025.0012308508',
                'ExternalID': '10004305943',
                'saida_Workflow': 234,
                'dadosPedido_dtCarregamento': 20250528,
                'saida_DSTI_ValRend_1Tit': Decimal('1237.00000000000000000000'),
                'saida_DSTI_ValRend_2Tit': Decimal('0E-20'),
                'dadosCli1_codCliente': 2004320322,
                'dadosCli1_dtNascimento': 19850203,
                'dadosCli1_outrosRendimentos': Decimal('0E-20'),
                'dadosCli1_rendimentos': Decimal('1237.00000000000000000000'),
                'dadosCli2_codCliente': -99999,
                'dadosCli2_dtNascimento': -99999,
                'dadosCli2_outrosRendimentos': Decimal('-99999.99000000000523868948'),
                'dadosCli2_rendimentos': Decimal('-99999.99000000000523868948'),
                'dadosICC1_var03': 'Activo',
                'dadosICC1_var20': Decimal('13436.80999999999949068297'),
                'dadosICC1_var21': Decimal('19301.68999999999869032763'),
                'dadosICC1_var23': 87,
                'dadosICC1_var24': 0,
                'dadosICC2_var03': 'N/A',
                'dadosICC2_var20': Decimal('-99999.99000000000523868948'),
                'dadosICC2_var21': Decimal('-99999.99000000000523868948'),
                'dadosICC2_var23': -99999,
                'dadosICC2_var24': -99999,
                'cRCCli1_var02': 0,
                'cRCCli1_var03': 0,
                'cRCCli1_var04': 0,
                'cRCCli1_var07': '20250401',
                'cRCCli1_var10': '30994',
                'cRCCli1_var11': '297',
                'cRCCli1_var12': 'F',
                'cRCCli1_var14': Decimal('17269.00000000000000000000'),
                'cRCCli1_var15': Decimal('6453.00000000000000000000'),
                'cRCCli1_var16': Decimal('0E-20'),
                'cRCCli1_var17': Decimal('6156.00000000000000000000'),
                'cRCCli1_var18': Decimal('0E-20'),
                'cRCCli1_var20': Decimal('0E-20'),
                'cRCCli1_var21': Decimal('297.00000000000000000000'),
                'cRCCli2_var02': -99999,
                'cRCCli2_var03': -99999,
                'cRCCli2_var04': -99999,
                'cRCCli2_var07': '99999999',
                'cRCCli2_var10': 'N/A',
                'cRCCli2_var11': 'N/A',
                'cRCCli2_var12': 'N/A',
                'cRCCli2_var14': Decimal('-99999.99000000000523868948'),
                'cRCCli2_var15': Decimal('-99999.99000000000523868948'),
                'cRCCli2_var16': Decimal('-99999.99000000000523868948'),
                'cRCCli2_var17': Decimal('-99999.99000000000523868948'),
                'cRCCli2_var18': Decimal('-99999.99000000000523868948'),
                'cRCCli2_var20': Decimal('-99999.99000000000523868948'),
                'cRCCli2_var21': Decimal('-99999.99000000000523868948'),
                'rej12m': 0,
                'cRCCli1_var01': '0',
                'dadosCli1_tipoHabitacao': 2,
                'dadosCli1_tipoProfissao': 45,
                'dadosICC1_var01': 532,
                'dadosPV_canalNegocio': 'D',
                'dadosICC1_var05': 0,
                'dadosICC1_var06': 0,
                'dadosICC1_var07': 0,
                'dadosICC1_var12': 0,
                'dadosICC1_var13': 0,
                'dadosICC1_var14': 0,
                'dadosICC1_var15': 0,
                'dadosICC1_var17': 'BS6',
                'dadosICC1_var28': '',
                'cRCCli2_var01': 'N/A',
                'dadosCli2_tipoHabitacao': -99999,
                'dadosCli2_tipoProfissao': -99999,
                'dadosICC2_var01': -99999,
                'dadosICC2_var05': -99999,
                'dadosICC2_var06': -99999,
                'dadosICC2_var07': -99999,
                'dadosICC2_var12': -99999,
                'dadosICC2_var13': -99999,
                'dadosICC2_var14': -99999,
                'dadosICC2_var15': -99999,
                'dadosICC2_var17': 'N/A',
                'dadosICC2_var28': 'N/A',
                'dadosCli3_codCliente': -99999,
                'dadosCli3_dtNascimento': -99999,
                'cRCCli3_var01': 'N/A',
                'cRCCli3_var02': -99999,
                'cRCCli3_var03': -99999,
                'cRCCli3_var04': -99999,
                'cRCCli3_var07': '99999999',
                'dadosCli3_tipoHabitacao': -99999,
                'dadosCli3_tipoProfissao': -99999,
                'dadosICC3_var01': -99999,
                'dadosICC3_var03': 'N/A',
                'dadosICC3_var05': -99999,
                'dadosICC3_var06': -99999,
                'dadosICC3_var07': -99999,
                'dadosICC3_var12': -99999,
                'dadosICC3_var13': -99999,
                'dadosICC3_var14': -99999,
                'dadosICC3_var15': -99999,
                'dadosICC3_var17': 'N/A',
                'dadosICC3_var28': 'N/A',
                'dadosCli1_NIFcliente': 211870781,
                'dadosCli2_NIFcliente': -99999
            }
        }
        context=None
        response=predict.run_model(event, context)
        pprint.pprint(json.loads(response['body']))
        testing_logger.info(f" headers: {response['headers']}")
        testing_logger.info(f" statusCode: {response['statusCode']}")
    except Exception as e:
        testing_logger.error(e)
        raise e