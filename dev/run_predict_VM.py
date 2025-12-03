from sqlalchemy import *
import pyodbc
import pandas as pd
import numpy as np

conn = 'mssql+pyodbc://CBFOANOR/tCPA_CGD?Trusted_Connection=yes&driver=ODBC+Driver+17+for+SQL+Server'
fetch = 'all'

qry_univ0 = '''SELECT DISTINCT top(3)
         dadosUltDecisao.OrderID, 
         dadosUltDecisao.OrderID as ExternalID, 
         tbl_Guardean_Saida.verWorkflow --, as verWorkflow, 
         tbl_Guardean_dadosPedido.dtCarregamento,
            
         dadosUltDecisao.DSTI_ValRend_1Tit,
         tbl_Guardean_dadosCli2.rendimentos + tbl_Guardean_dadosCli2.outrosRendimentos as DSTI_ValRend_2Tit,
         ----------------------------------
         tbl_Guardean_dadosCli1.codCliente, 
         tbl_Guardean_dadosCli1.dtNascimento, 
         tbl_Guardean_dadosCli1.outrosRendimentos, 
         tbl_Guardean_dadosCli1.rendimentos, 
         tbl_Guardean_dadosCli2.codCliente, 
         tbl_Guardean_dadosCli2.dtNascimento,
         tbl_Guardean_dadosCli2.outrosRendimentos, 
         tbl_Guardean_dadosCli2.rendimentos,
         ----------------------------------
         tbl_Guardean_dadosICC1.var03,
         tbl_Guardean_dadosICC1.var20,
         tbl_Guardean_dadosICC1.var21,
         tbl_Guardean_dadosICC1.var23,
         tbl_Guardean_dadosICC1.var24,
         
         tbl_Guardean_dadosICC2.var03,
         tbl_Guardean_dadosICC2.var20,
         tbl_Guardean_dadosICC2.var21,
         tbl_Guardean_dadosICC2.var23,
         tbl_Guardean_dadosICC2.var24,
         ----------------------------------
            tbl_Guardean_cRCCli1.var02,
            tbl_Guardean_cRCCli1.var03,
            tbl_Guardean_cRCCli1.var04,
            tbl_Guardean_cRCCli1.var07,
            tbl_Guardean_cRCCli1.var10,
            tbl_Guardean_cRCCli1.var11,
            tbl_Guardean_cRCCli1.var12,
            tbl_Guardean_cRCCli1.var14,
            tbl_Guardean_cRCCli1.var15,
            tbl_Guardean_cRCCli1.var16,
            tbl_Guardean_cRCCli1.var17,
            tbl_Guardean_cRCCli1.var18,
            tbl_Guardean_cRCCli1.var20,
            tbl_Guardean_cRCCli1.var21,
            
            tbl_Guardean_cRCCli2.var02,
            tbl_Guardean_cRCCli2.var03,
            tbl_Guardean_cRCCli2.var04,
            tbl_Guardean_cRCCli2.var07,
            tbl_Guardean_cRCCli2.var10,
            tbl_Guardean_cRCCli2.var11,
            tbl_Guardean_cRCCli2.var12,
            tbl_Guardean_cRCCli2.var14,
            tbl_Guardean_cRCCli2.var15,
            tbl_Guardean_cRCCli2.var16,
            tbl_Guardean_cRCCli2.var17,
            tbl_Guardean_cRCCli2.var18,
            tbl_Guardean_cRCCli2.var20,
            tbl_Guardean_cRCCli2.var21,
            
            --tbl_Guardean_dadosPedidoFEC.PropRTits
            0 AS Nb_rejected_AB,
            
            tbl_Guardean_cRCCli1.var01,
            tbl_Guardean_dadosCli1.tipoHabitacao,
            tbl_Guardean_dadosCli1.tipoProfissao,
            tbl_Guardean_dadosICC1.var01,
            tbl_Guardean_dadosPV.canalNegocio,
            tbl_Guardean_dadosICC1.var05,
            tbl_Guardean_dadosICC1.var06,
            tbl_Guardean_dadosICC1.var07,
            tbl_Guardean_dadosICC1.var12,
            tbl_Guardean_dadosICC1.var13,
            tbl_Guardean_dadosICC1.var14,
            tbl_Guardean_dadosICC1.var15,
            tbl_Guardean_dadosICC1.var17,
            tbl_Guardean_dadosICC1.var28,
            
            tbl_Guardean_cRCCli2.var01,
            tbl_Guardean_dadosCli2.tipoHabitacao,
            tbl_Guardean_dadosCli2.tipoProfissao,
            tbl_Guardean_dadosICC2.var01,
            tbl_Guardean_dadosICC2.var05,
            tbl_Guardean_dadosICC2.var06,
            tbl_Guardean_dadosICC2.var07,
            tbl_Guardean_dadosICC2.var12,
            tbl_Guardean_dadosICC2.var13,
            tbl_Guardean_dadosICC2.var14,
            tbl_Guardean_dadosICC2.var15,
            tbl_Guardean_dadosICC2.var17,
            tbl_Guardean_dadosICC2.var28,
            
            
            tbl_Guardean_dadosCli3.codCliente, 
            tbl_Guardean_dadosCli3.dtNascimento, 
            tbl_Guardean_cRCCli3.var01, 
            tbl_Guardean_cRCCli3.var02, 
            tbl_Guardean_cRCCli3.var03, 
            tbl_Guardean_cRCCli3.var04, 
            tbl_Guardean_cRCCli3.var07, 
            tbl_Guardean_dadosCli3.tipoHabitacao,
            tbl_Guardean_dadosCli3.tipoProfissao,
            tbl_Guardean_dadosICC3.var01,
            tbl_Guardean_dadosICC3.var03,
            tbl_Guardean_dadosICC3.var05,
            tbl_Guardean_dadosICC3.var06,
            tbl_Guardean_dadosICC3.var07,
            tbl_Guardean_dadosICC3.var12,
            tbl_Guardean_dadosICC3.var13,
            tbl_Guardean_dadosICC3.var14,
            tbl_Guardean_dadosICC3.var15,
            tbl_Guardean_dadosICC3.var17,
            tbl_Guardean_dadosICC3.var28
                 
    
     FROM [tbl_tailoredCPA_JSON2Run] dadosUltDecisao
     LEFT JOIN [tCPA_CGD].[dbo].tbl_Guardean_dadosPedido ON dadosUltDecisao.OrderID = tbl_Guardean_dadosPedido.OrderID
     LEFT JOIN [tCPA_CGD].[dbo].tbl_Guardean_dadosPV ON dadosUltDecisao.OrderID = tbl_Guardean_dadosPV.OrderID
     LEFT JOIN [tCPA_CGD].[dbo].tbl_Guardean_dadosBem ON dadosUltDecisao.OrderID = tbl_Guardean_dadosBem.OrderID
     LEFT JOIN [tCPA_CGD].[dbo].tbl_Guardean_dadosPedidoFEC ON dadosUltDecisao.OrderID = tbl_Guardean_dadosPedidoFEC.OrderID
     LEFT JOIN [tCPA_CGD].[dbo].tbl_Guardean_dadosCli1 ON dadosUltDecisao.OrderID = tbl_Guardean_dadosCli1.OrderID
     LEFT JOIN [tCPA_CGD].[dbo].tbl_Guardean_dadosCli2 ON dadosUltDecisao.OrderID = tbl_Guardean_dadosCli2.OrderID
     LEFT JOIN [tCPA_CGD].[dbo].tbl_Guardean_dadosCli3 ON dadosUltDecisao.OrderID = tbl_Guardean_dadosCli3.OrderID
     
     LEFT JOIN [tCPA_CGD].[dbo].tbl_Guardean_dadosICC1 ON dadosUltDecisao.OrderID = tbl_Guardean_dadosICC1.OrderID
     LEFT JOIN [tCPA_CGD].[dbo].tbl_Guardean_dadosICC2 ON dadosUltDecisao.OrderID = tbl_Guardean_dadosICC2.OrderID
     LEFT JOIN [tCPA_CGD].[dbo].tbl_Guardean_dadosICC3 ON dadosUltDecisao.OrderID = tbl_Guardean_dadosICC3.OrderID
     
     LEFT JOIN [tCPA_CGD].[dbo].tbl_Guardean_cRCCli1 ON dadosUltDecisao.OrderID = tbl_Guardean_cRCCli1.OrderID
     LEFT JOIN [tCPA_CGD].[dbo].tbl_Guardean_cRCCli2 ON dadosUltDecisao.OrderID = tbl_Guardean_cRCCli2.OrderID
     LEFT JOIN [tCPA_CGD].[dbo].tbl_Guardean_cRCCli3 ON dadosUltDecisao.OrderID = tbl_Guardean_cRCCli3.OrderID
     
     LEFT JOIN [tCPA_CGD].tbl_Guardean_bureauIntCli1 ON dadosUltDecisao.OrderID = tbl_Guardean_bureauIntCli1.OrderID
     LEFT JOIN [tCPA_CGD].tbl_Guardean_bureauIntCli2 ON dadosUltDecisao.OrderID = tbl_Guardean_bureauIntCli2.OrderID
     
     WHERE (tbl_Guardean_dadosPV.codSupervisor NOT IN (390,391,392,220,251) 
     AND tbl_Guardean_dadosPV.canalNegocio IN ('A','L','D') 
     AND tbl_Guardean_dadosBem.codBem IN (9000, 9900, 9200) 
     AND tbl_Guardean_dadosCli1.tipoCliente = 'P' ) 
    OR (tbl_Guardean_dadosPV.codSupervisor NOT IN (390,391,392,220,251) 
     AND tbl_Guardean_dadosPV.canalNegocio IN ('D') 
     AND  NOT (tbl_Guardean_dadosBem.codBem < 6000 
     OR tbl_Guardean_dadosBem.codBem = 8000 
     OR tbl_Guardean_dadosBem.codBem IN (9000, 9900, 9200)) 
     AND tbl_Guardean_dadosCli1.tipoCliente = 'P')'''

engine_dc_agmir = create_engine(conn)
meta_dc_agmir = MetaData()
meta_dc_agmir.reflect(bind=engine_dc_agmir,views=True)
curs = engine_dc_agmir.connect()
results = curs.execute(text(qry_univ0))
results_keys = results.keys()

if isinstance(fetch, (int, np.integer)):
    univ = results.fetchmany(fetch)
else:
    univ = results.fetchall()
curs.close()

columns = ['OrderID',
           'ExternalID',
         'saida_Workflow',
           'dadosPedido_dtCarregamento',
         'saida_DSTI_ValRend_1Tit',
         'saida_DSTI_ValRend_2Tit',
           
         'dadosCli1_codCliente',
         'dadosCli1_dtNascimento',
         'dadosCli1_outrosRendimentos',
         'dadosCli1_rendimentos',
         
         'dadosCli2_codCliente',
         'dadosCli2_dtNascimento',
         'dadosCli2_outrosRendimentos',
         'dadosCli2_rendimentos',
           
         'dadosICC1_var03',
         'dadosICC1_var20',
         'dadosICC1_var21',
         'dadosICC1_var23',
         'dadosICC1_var24',
           
         'dadosICC2_var03',
         'dadosICC2_var20',
         'dadosICC2_var21',
         'dadosICC2_var23',
         'dadosICC2_var24',
           
         'cRCCli1_var02',
         'cRCCli1_var03',
         'cRCCli1_var04',
         'cRCCli1_var07',
         'cRCCli1_var10',
         'cRCCli1_var11',
         'cRCCli1_var12',
         'cRCCli1_var14',
         'cRCCli1_var15',
         'cRCCli1_var16',
         'cRCCli1_var17',
         'cRCCli1_var18',
         'cRCCli1_var20',
         'cRCCli1_var21',
           
         'cRCCli2_var02',
         'cRCCli2_var03',
         'cRCCli2_var04',
         'cRCCli2_var07',
         'cRCCli2_var10',
         'cRCCli2_var11',
         'cRCCli2_var12',
         'cRCCli2_var14',
         'cRCCli2_var15',
         'cRCCli2_var16',
         'cRCCli2_var17',
         'cRCCli2_var18',
         'cRCCli2_var20',
         'cRCCli2_var21',
          'rej12m',
    
        'cRCCli1_var01',
        'dadosCli1_tipoHabitacao',
        'dadosCli1_tipoProfissao',
        'dadosICC1_var01',
        'dadosPV_canalNegocio',
        'dadosICC1_var05',
        'dadosICC1_var06',
        'dadosICC1_var07',
        'dadosICC1_var12',
        'dadosICC1_var13',
        'dadosICC1_var14',
        'dadosICC1_var15',
        'dadosICC1_var17',
        'dadosICC1_var28',
           
        'cRCCli2_var01',
        'dadosCli2_tipoHabitacao',
        'dadosCli2_tipoProfissao',
        'dadosICC2_var01',
        'dadosICC2_var05',
        'dadosICC2_var06',
        'dadosICC2_var07',
        'dadosICC2_var12',
        'dadosICC2_var13',
        'dadosICC2_var14',
        'dadosICC2_var15',
        'dadosICC2_var17',
        'dadosICC2_var28',
           
        'dadosCli3_codCliente',
        'dadosCli3_dtNascimento',  
        'cRCCli3_var01',
        'cRCCli3_var02',
        'cRCCli3_var03',
        'cRCCli3_var04',
        'cRCCli3_var07',
        'dadosCli3_tipoHabitacao',
        'dadosCli3_tipoProfissao',
        'dadosICC3_var01',
        'dadosICC3_var03',
        'dadosICC3_var05',
        'dadosICC3_var06',
        'dadosICC3_var07',
        'dadosICC3_var12',
        'dadosICC3_var13',
        'dadosICC3_var14',
        'dadosICC3_var15',
        'dadosICC3_var17',
        'dadosICC3_var28',
        # 'dim_proposta_key_proposta',
        #      'fact_propostas_key_contrato', 
        #      'dim_status_status', 
        #      'dim_status_desc_status',
        #    'dim_user_cod_user',
         #  'dadosCli1_NIFcliente',
         #  'dadosCli2_NIFcliente'
          # 'fact_propostas_cod_motivo_forcagem'
          ]

from predict import get_predict, VM_logger

#import warnings
#warnings.filterwarnings("ignore")
resi = []
for jj,wi in enumerate(univ):    
    resIN = {columns[j]:w for j,w in enumerate(wi)}
    	
    resOUT = get_predict(jj, resIN)
    
    resi.append(resOUT)

dd = pd.DataFrame(resi)

import sqlalchemy as db
import urllib

# params = urllib.parse.quote_plus("DRIVER={SQL Server Native Client 11.0};"
#                                  "SERVER=CBFOANOR;"
#                                  "DATABASE=tCPA_CGD;"
#                                  "Trusted_Connection=yes;")
# dd['nome_modelo'] = 'sc'
# dd['DSTI_ValRend_1Tit'] = dd['saida_DSTI_ValRend_1Tit']
# engine = db.create_engine("mssql+pyodbc:///?odbc_connect={}".format(params))
# dd[['OrderID','nome_modelo','scoreML', 'scoreML_cut', 'DSTI_ValRend_1Tit']].to_sql('tbl_tailoredCPA_JSON2Run', con=engine, schema='dbo', if_exists='replace', index=False)
# #replace
# #fail
