import logging
import json
from decimal import Decimal
import pickle
from numpy import inf, nan, sqrt, log
from pandas import cut, Series
from scipy import special
from scorecard_tools import build_features as bf
import os
logger = logging.getLogger()
logger.setLevel(os.environ['LOG_LEVEL'] or 'INFO')
# logger.setLevel('INFO')

#
#Endpoint should be called with the model_name and external_id as a parameter
#
def run_model(event, context):

    try:
        model_name = event['queryStringParameters'].get('model_name')
        external_id = event['queryStringParameters'].get('external_id')
        
        if isinstance(event['body'], dict):
            req_body = event['body']
        else:
            req_body = json.loads(event['body'])
        
        logger.info(f"Starting model {model_name} for externalID {external_id}")
        ## O vosso modelo corre aqui
        model_response = get_predict(external_id, req_body)
        ##   

        logger.info(f"Ending model {model_name} for externalID {external_id}")
        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({"modelID": model_name, "externalID": external_id, "Result": model_response})
        }

    except RuntimeError as e:
        logger.error(f"Error: error {str(e)}")
        return {
            'statusCode': 400,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'message': str(e)})
        }

def get_predict(externalID, resIN):
    """Generates prediction

    Args:
        externalID (_type_): _description_
        resIN (_type_): _description_
    """
    
    with open('models/numx_final_model_catboost.pkl', 'rb') as f:
        modelC = pickle.load(f)

    with open('models/set_final_model_catboost_calibrated.sav', 'rb') as f:
        calib = pickle.load(f)

    out1 = {}
    
    out1['numx_Cli12_CRC_cc_rev_max'] = bf.set_Cli12_agg(bf.float_filter(bf.set_CRC_cc_rev((resIN["OrderID"],
                        resIN["cRCCli1_var02"],
                        resIN["cRCCli1_var03"],
                        resIN["cRCCli1_var04"],
                        resIN["cRCCli1_var07"],
                        resIN["cRCCli1_var10"],
                        resIN["cRCCli1_var11"],
                        resIN["cRCCli1_var12"],
                        resIN["cRCCli1_var15"],
                        resIN["cRCCli1_var16"],
                        resIN["cRCCli1_var17"],
                        resIN["cRCCli1_var18"],
                        resIN["dadosCli1_codCliente"],
                        resIN["dadosPedido_dtCarregamento"])
                    )),
        bf.float_filter(bf.set_CRC_cc_rev((resIN["OrderID"],
                            resIN["cRCCli2_var02"],
                            resIN["cRCCli2_var03"],
                            resIN["cRCCli2_var04"],
                            resIN["cRCCli2_var07"],
                            resIN["cRCCli2_var10"],
                            resIN["cRCCli2_var11"],
                            resIN["cRCCli2_var12"],
                            resIN["cRCCli2_var15"],
                            resIN["cRCCli2_var16"],
                            resIN["cRCCli2_var17"],
                            resIN["cRCCli2_var18"],
                            resIN["dadosCli2_codCliente"],
                            resIN["dadosPedido_dtCarregamento"])
                        )),'max')
    
    out1['numx_Cli12_CRC_ValResp_CredPot_max'] = bf.set_Cli12_agg(bf.float_filter(bf.set_CRC_ValResp_CredPot((resIN["OrderID"],
                        resIN["cRCCli1_var02"],
                    resIN["cRCCli1_var03"],
                    resIN["cRCCli1_var04"],
                    resIN["cRCCli1_var07"],
                    resIN["cRCCli1_var10"],
                    resIN["cRCCli1_var11"],
                    resIN["cRCCli1_var12"],
                    resIN["cRCCli1_var21"],
                    resIN["dadosCli1_codCliente"],
                    resIN["dadosPedido_dtCarregamento"])
                    )),
        bf.float_filter(bf.set_CRC_ValResp_CredPot((resIN["OrderID"],
                        resIN["cRCCli2_var02"],
                    resIN["cRCCli2_var03"],
                    resIN["cRCCli2_var04"],
                    resIN["cRCCli2_var07"],
                    resIN["cRCCli2_var10"],
                    resIN["cRCCli2_var11"],
                    resIN["cRCCli2_var12"],
                    resIN["cRCCli2_var21"],
                    resIN["dadosCli2_codCliente"],
                    resIN["dadosPedido_dtCarregamento"])
                        )),'max')
    
    out1['numx_Cli12_CRC_Cons_Cred_Perc_max'] = bf.set_Cli12_agg(bf.float_filter(bf.set_CRC_Cons_Cred_Perc((resIN["OrderID"],
                        resIN["cRCCli1_var02"],
                    resIN["cRCCli1_var03"],
                    resIN["cRCCli1_var04"],
                    resIN["cRCCli1_var07"],
                    resIN["cRCCli1_var10"],
                    resIN["cRCCli1_var11"],
                    resIN["cRCCli1_var12"],
                    resIN["cRCCli1_var14"],
                    resIN["dadosCli1_codCliente"],
                    resIN["dadosPedido_dtCarregamento"])
                    )),
        bf.float_filter(bf.set_CRC_Cons_Cred_Perc((resIN["OrderID"],
                        resIN["cRCCli2_var02"],
                    resIN["cRCCli2_var03"],
                    resIN["cRCCli2_var04"],
                    resIN["cRCCli2_var07"],
                    resIN["cRCCli2_var10"],
                    resIN["cRCCli2_var11"],
                    resIN["cRCCli2_var12"],
                    resIN["cRCCli2_var14"],
                    resIN["dadosCli2_codCliente"],
                    resIN["dadosPedido_dtCarregamento"])
                        )),'max')
    
    out1['numx_Cli12_CRC_Hab_Cred_Perc_max'] = bf.set_Cli12_agg(bf.float_filter(bf.set_CRC_Hab_Cred_Perc((resIN["OrderID"],
                        resIN["cRCCli1_var02"],
                    resIN["cRCCli1_var03"],
                    resIN["cRCCli1_var04"],
                    resIN["cRCCli1_var07"],
                    resIN["cRCCli1_var10"],
                    resIN["cRCCli1_var11"],
                    resIN["cRCCli1_var12"],
                    resIN["cRCCli1_var20"],
                    resIN["dadosCli1_codCliente"],
                    resIN["dadosPedido_dtCarregamento"])
                    )),
        bf.float_filter(bf.set_CRC_Hab_Cred_Perc((resIN["OrderID"],
                        resIN["cRCCli2_var02"],
                    resIN["cRCCli2_var03"],
                    resIN["cRCCli2_var04"],
                    resIN["cRCCli2_var07"],
                    resIN["cRCCli2_var10"],
                    resIN["cRCCli2_var11"],
                    resIN["cRCCli2_var12"],
                    resIN["cRCCli2_var20"],
                    resIN["dadosCli2_codCliente"],
                    resIN["dadosPedido_dtCarregamento"])
                        )),'max')
    
    out1['numx_Cli12_Idade_sum'] = bf.set_Cli12_agg(
                bf.float_filter(bf.set_Cli_Idade(
                    (
                        resIN["OrderID"],
                        resIN["dadosCli1_dtNascimento"],
                        resIN["dadosCli1_codCliente"],
                        resIN["dadosPedido_dtCarregamento"],
                    )
                )),
                bf.float_filter(bf.set_Cli_Idade(
                    (
                        resIN["OrderID"],
                        resIN["dadosCli2_dtNascimento"],
                        resIN["dadosCli2_codCliente"],
                        resIN["dadosPedido_dtCarregamento"],
                    )
                )),
                var_agg="sum",
            )
    
    out1['catx_Cli12_Rend_sum'] = bf.set_bins(bf.set_Cli12_agg(
                bf.float_filter(bf.set_Cli_Rend(
                    (
                        resIN["OrderID"],
                        resIN["dadosCli1_rendimentos"],
                        resIN["dadosCli1_outrosRendimentos"],
                        resIN["dadosCli1_codCliente"],
                        resIN["dadosPedido_dtCarregamento"],
                        resIN["saida_DSTI_ValRend_1Tit"],
                        resIN["saida_Workflow"],
                    )
                )),
                bf.float_filter(bf.set_Cli_Rend(
                    (
                        resIN["OrderID"],
                        resIN["dadosCli2_rendimentos"],
                        resIN["dadosCli2_outrosRendimentos"],
                        resIN["dadosCli2_codCliente"],
                        resIN["dadosPedido_dtCarregamento"],
                        resIN["saida_DSTI_ValRend_2Tit"],
                        resIN["saida_Workflow"],
                    )
                )),
                var_agg="sum",
            ),[-inf,1000,1500,2000,inf])
    
    
    
    out1['numx_ICC_Cli12_var23_max'] = bf.set_Cli12_agg(
                bf.float_filter(
                    bf.transf_ICC_var23(resIN["dadosICC1_var23"]),
                    )
                ,
                bf.float_filter(
                    bf.transf_ICC_var23(resIN["dadosICC2_var23"],wnans=True)
                    )
                ,
                var_agg="max",
            )
    
    out1['numx_ICC_Cli12_var24_max'] = bf.set_Cli12_agg(
                bf.float_filter(
                    bf.transf_ICC_var23(resIN["dadosICC1_var24"]),
                    )
                ,
                bf.float_filter(
                    bf.transf_ICC_var23(resIN["dadosICC2_var24"],wnans=True)
                    )
                ,
                var_agg="max",
            )
    
    
    w = out1['numx_ICC_Cli12_var24_max']
    f2k = out1['numx_ICC_Cli12_var23_max']
    if (bf.is_number(w) and f2k != 0):
        out1['numx_ICC_Cli12_PSCs_max'] = (w/f2k if w/f2k <=1 else 1) 
    else:
        out1['numx_ICC_Cli12_PSCs_max'] = (0 if f2k!=0 else nan)
    
    out1['numx_Cli12_Var_Exp_12m_max'] = bf.set_Cli12_agg(
                bf.float_filter(bf.set_Cli_Var_Exp_12m(
                    (
                        resIN["OrderID"],
                        resIN["dadosCli1_codCliente"],
                    resIN["dadosICC1_var03"],
                    resIN["dadosICC1_var20"],
                    resIN["dadosICC1_var21"],
                    resIN["dadosPedido_dtCarregamento"],
                    )
                )),
                bf.float_filter(bf.set_Cli_Var_Exp_12m(
                    (
                        resIN["OrderID"],
                        resIN["dadosCli2_codCliente"],
                    resIN["dadosICC2_var03"],
                    resIN["dadosICC2_var20"],
                    resIN["dadosICC2_var21"],
                    resIN["dadosPedido_dtCarregamento"],
                    )
                )),
                var_agg="max",
            )
    
    out1['Cli12RejApps12m'] = bf.float_filter(resIN['rej12m'])
    
    ### EXCL DEV
    w = (                   resIN["OrderID"],
                        resIN["cRCCli1_var01"],
                        resIN["cRCCli1_var07"],
                        resIN["dadosCli1_codCliente"],
                        resIN["dadosPedido_dtCarregamento"]
        )
    exclInsolvencyCli1 = bf.set_Cli_flag_insolvency(w)   
    w = (                   resIN["OrderID"],
                            resIN["cRCCli2_var01"],
                            resIN["cRCCli2_var07"],
                            resIN["dadosCli2_codCliente"],
                            resIN["dadosPedido_dtCarregamento"]
        )
    exclInsolvencyCli2 = bf.set_Cli_flag_insolvency(w) 
    w = (                   resIN["OrderID"],
                            resIN["cRCCli3_var01"],
                            resIN["cRCCli3_var07"],
                            resIN["dadosCli3_codCliente"],
                            resIN["dadosPedido_dtCarregamento"]
        )
    exclInsolvencyCli3 = bf.set_Cli_flag_insolvency(w)   
    out1['exclInsolvency'] = exclInsolvencyCli1|exclInsolvencyCli2|exclInsolvencyCli3

    w = (                   resIN["OrderID"],
                            resIN["cRCCli1_var03"],
                            resIN["cRCCli1_var07"],
                            resIN["dadosCli1_codCliente"],
                            resIN["dadosPedido_dtCarregamento"]
        )
    exclWoff500Cli1 = bf.set_Cli_flag_woff_500(w)
    exclWoff50Cli1 = bf.set_Cli_flag_woff_50_500(w)
    w = (                   resIN["OrderID"],
                            resIN["cRCCli2_var03"],
                            resIN["cRCCli2_var07"],
                            resIN["dadosCli1_codCliente"],
                            resIN["dadosPedido_dtCarregamento"]
        )
    exclWoff500Cli2 = bf.set_Cli_flag_woff_500(w)   
    exclWoff50Cli2 = bf.set_Cli_flag_woff_50_500(w)
    w = (                   resIN["OrderID"],
                            resIN["cRCCli3_var03"],
                            resIN["cRCCli3_var07"],
                            resIN["dadosCli3_codCliente"],
                            resIN["dadosPedido_dtCarregamento"]
        )
    exclWoff500Cli3 = bf.set_Cli_flag_woff_500(w)   
    exclWoff50Cli3 = bf.set_Cli_flag_woff_50_500(w)   

    out1['exclWoff500'] = exclWoff500Cli1|exclWoff500Cli2|exclWoff500Cli3
    out1['exclWoff50'] = exclWoff50Cli1|exclWoff50Cli2|exclWoff50Cli3

    w = (                   resIN["OrderID"],
                            resIN["dadosCli1_tipoHabitacao"],
                            resIN["dadosCli1_codCliente"]
        )
    exclHousingCli1 = bf.set_Cli_flag_housing(w) 
    w = (                   resIN["OrderID"],
                            resIN["dadosCli2_tipoHabitacao"],
                            resIN["dadosCli2_codCliente"]
        )
    exclHousingCli2 = bf.set_Cli_flag_housing(w)  
    w = (                   resIN["OrderID"],
                            resIN["dadosCli3_tipoHabitacao"],
                            resIN["dadosCli3_codCliente"]
        )
    exclHousingCli3 = bf.set_Cli_flag_housing(w)   
    out1['exclHousing'] = exclHousingCli1|exclHousingCli2|exclHousingCli3

    w = (                   resIN["OrderID"],
                            resIN["dadosCli1_dtNascimento"],
                            resIN["dadosCli1_codCliente"],
                            resIN["dadosPedido_dtCarregamento"]
        )
    exclAgeCli1 = bf.set_Cli_flag_insuficient_age(w) 
    w = (                   resIN["OrderID"],
                            resIN["dadosCli2_dtNascimento"],
                            resIN["dadosCli2_codCliente"],
                            resIN["dadosPedido_dtCarregamento"]
        )
    exclAgeCli2 = bf.set_Cli_flag_insuficient_age(w) 
    w = (                   resIN["OrderID"],
                            resIN["dadosCli3_dtNascimento"],
                            resIN["dadosCli3_codCliente"],
                            resIN["dadosPedido_dtCarregamento"]
        )
    exclAgeCli3 = bf.set_Cli_flag_insuficient_age21(w)  
    out1['exclAge'] = exclAgeCli1|exclAgeCli2|exclAgeCli3

    w = (                   resIN["OrderID"],
                            resIN["dadosCli1_tipoProfissao"],
                            resIN["dadosCli1_codCliente"]
        )
    exclProfessionCli1 = bf.set_Cli_flag_profession(w) 
    w = (                   resIN["OrderID"],
                            resIN["dadosCli2_tipoProfissao"],
                            resIN["dadosCli2_codCliente"]
        )
    exclProfessionCli2 = bf.set_Cli_flag_profession(w) 
    w = (                   resIN["OrderID"],
                            resIN["dadosCli3_tipoProfissao"],
                            resIN["dadosCli3_codCliente"]
        )
    exclProfessionCli3 = bf.set_Cli_flag_profession(w)  
    out1['exclProfession'] = exclProfessionCli1&exclProfessionCli2&exclProfessionCli3

    w = (                   resIN["OrderID"],
                            resIN["cRCCli1_var02"],
                            resIN["cRCCli1_var07"],
                            resIN["dadosICC1_var01"],
                            resIN["dadosCli1_codCliente"],
                            resIN["dadosPedido_dtCarregamento"],
                            resIN["dadosPV_canalNegocio"]

        )
    exclOverdue50Cli1 = bf.set_Cli_flag_overdue(w) 
    w = (                   resIN["OrderID"],
                            resIN["cRCCli2_var02"],
                            resIN["cRCCli2_var07"],
                            resIN["dadosICC2_var01"],
                            resIN["dadosCli2_codCliente"],
                            resIN["dadosPedido_dtCarregamento"],
                            resIN["dadosPV_canalNegocio"]

        )
    exclOverdue50Cli2 = bf.set_Cli_flag_overdue(w) 
    w = (                   resIN["OrderID"],
                            resIN["cRCCli3_var02"],
                            resIN["cRCCli3_var07"],
                            resIN["dadosICC3_var01"],
                            resIN["dadosCli3_codCliente"],
                            resIN["dadosPedido_dtCarregamento"],
                            resIN["dadosPV_canalNegocio"]

        )
    exclOverdue50Cli3 = bf.set_Cli_flag_overdue(w) 
    out1['exclOverdue50'] = exclOverdue50Cli1|exclOverdue50Cli2|exclOverdue50Cli3

    w = (                   resIN["OrderID"],
                            resIN["cRCCli1_var04"],
                            resIN["cRCCli1_var07"],
                            resIN["dadosCli1_codCliente"],
                            resIN["dadosPedido_dtCarregamento"]

        )
    exclRenegotiatedCli1 = bf.set_Cli_flag_renegotiated(w) 
    w = (                   resIN["OrderID"],
                            resIN["cRCCli2_var04"],
                            resIN["cRCCli2_var07"],
                            resIN["dadosCli2_codCliente"],
                            resIN["dadosPedido_dtCarregamento"]

        )
    exclRenegotiatedCli2 = bf.set_Cli_flag_renegotiated(w)  
    w = (                   resIN["OrderID"],
                            resIN["cRCCli3_var04"],
                            resIN["cRCCli3_var07"],
                            resIN["dadosCli3_codCliente"],
                            resIN["dadosPedido_dtCarregamento"]

        )
    exclRenegotiatedCli3 = bf.set_Cli_flag_renegotiated(w)  
    out1['exclRenegotiated'] = exclRenegotiatedCli1|exclRenegotiatedCli2|exclRenegotiatedCli3

    w = (                   resIN["OrderID"],
                            resIN["dadosCli1_codCliente"],
                            resIN["dadosICC1_var03"],
                            resIN["dadosICC1_var05"],
                            resIN["dadosICC1_var06"],
                            resIN["dadosICC1_var07"],
                            resIN["dadosICC1_var12"],
                            resIN["dadosICC1_var13"],
                            resIN["dadosICC1_var14"],
                            resIN["dadosICC1_var15"],
                            resIN["dadosICC1_var17"],
                            resIN["dadosICC1_var28"],
                            resIN["dadosPedido_dtCarregamento"]

        )
    exclBadUsCli1 = bf.set_Cli_flag_BadUs(w) 
    w = (                   resIN["OrderID"],
                            resIN["dadosCli2_codCliente"],
                            resIN["dadosICC2_var03"],
                            resIN["dadosICC2_var05"],
                            resIN["dadosICC2_var06"],
                            resIN["dadosICC2_var07"],
                            resIN["dadosICC2_var12"],
                            resIN["dadosICC2_var13"],
                            resIN["dadosICC2_var14"],
                            resIN["dadosICC2_var15"],
                            resIN["dadosICC2_var17"],
                            resIN["dadosICC2_var28"],
                            resIN["dadosPedido_dtCarregamento"]

        )
    exclBadUsCli2 = bf.set_Cli_flag_BadUs(w) 
    w = (                   resIN["OrderID"],
                            resIN["dadosCli3_codCliente"],
                            resIN["dadosICC3_var03"],
                            resIN["dadosICC3_var05"],
                            resIN["dadosICC3_var06"],
                            resIN["dadosICC3_var07"],
                            resIN["dadosICC3_var12"],
                            resIN["dadosICC3_var13"],
                            resIN["dadosICC3_var14"],
                            resIN["dadosICC3_var15"],
                            resIN["dadosICC3_var17"],
                            resIN["dadosICC3_var28"],
                            resIN["dadosPedido_dtCarregamento"]

        )
    exclBadUsCli3 = bf.set_Cli_flag_BadUs(w) 
    out1['exclBadUs'] = exclBadUsCli1|exclBadUsCli2|exclBadUsCli3
    out1['exclDEV'] = any([out1['exclInsolvency'], out1['exclWoff500'], out1['exclWoff50'], out1['exclHousing'], out1['exclAge'], 
         out1['exclProfession'], out1['exclOverdue50'], out1['exclRenegotiated'], out1['exclBadUs']])
    
    for kk in out1.keys():
        resIN[kk] = out1[kk]
    resIN['numx_final_model_ml_pred_prob'] = modelC.predict_proba(Series(out1)[modelC.feature_names_])[1]

    fn = modelC.feature_names_

    resIN['numx_final_model_catboost_calibrated'] = calib.calibrated_classifiers_[0].predict_proba(Series([resIN[w] for w in fn],index=fn).to_frame().T)[:,1][0]
    resIN['numx_final_model_catboost_calibrated12'] = 1 - sqrt(1-resIN['numx_final_model_catboost_calibrated'])
    
    log_odds = special.logit(resIN['numx_final_model_catboost_calibrated'])
    log_odds12 = special.logit(resIN['numx_final_model_catboost_calibrated12'])
    pdo = 20
    factor = pdo/log(2)
    base_score = 500
    odd_ratio = 3 
    offset = base_score - factor*log(odd_ratio)
    #offset
    
    scores = offset - factor* log_odds
    scores12 = offset - factor* log_odds12
    
    resIN['numx_final_model_catboost_calibrated_logodds'] = log_odds
    resIN['numx_final_model_catboost_calibrated_logodds_score'] = scores
    
    resIN['numx_final_model_catboost_calibrated_logodds12'] = log_odds12
    resIN['numx_final_model_catboost_calibrated_logodds_score12'] = scores12
        
    for vv in ['exclInsolvency',
     'exclWoff500',
     'exclWoff50',
     'exclHousing',
     'exclAge',
     'exclProfession',
     'exclOverdue50',
     'exclRenegotiated',
     'exclBadUs',
     'exclDEV']:
        resIN[vv] = (resIN[vv])*1
    
    resIN['pd12'] = resIN['numx_final_model_catboost_calibrated12']
    resIN['scoreML'] = resIN['numx_final_model_catboost_calibrated_logodds_score12']
    
    bbinss = [  -inf, 536.17, 550.14, 570.26, 589.62,    inf]
    resIN['scoreML_cut'] = cut(Series(resIN['scoreML']),bbinss, labels=['BS2','BS3','BS4','BS5','BS6']).values[0]
    
    if resIN['exclDEV'] == 1:
        resIN['scoreML_cut'] = 'BS1'
    
    for key, value in resIN.items():
        if isinstance(value, Decimal):
            resIN[key] = str(value)
    
    output_cols = [
        'Cli12RejApps12m',
        'ExternalID',
        'OrderID',
        'catx_Cli12_Rend_sum',
        'exclAge',
        'exclBadUs',
        'exclDEV',
        'exclHousing',
        'exclInsolvency',
        'exclOverdue50',
        'exclProfession',
        'exclRenegotiated',
        'exclWoff50',
        'exclWoff500',
        'numx_Cli12_CRC_Cons_Cred_Perc_max',
        'numx_Cli12_CRC_Hab_Cred_Perc_max',
        'numx_Cli12_CRC_ValResp_CredPot_max',
        'numx_Cli12_CRC_cc_rev_max',
        'numx_Cli12_Idade_sum',
        'numx_Cli12_Var_Exp_12m_max',
        'numx_ICC_Cli12_PSCs_max',
        'numx_ICC_Cli12_var23_max',
        'numx_ICC_Cli12_var24_max',
        'numx_final_model_catboost_calibrated',
        'numx_final_model_catboost_calibrated12',
        'numx_final_model_catboost_calibrated_logodds',
        'numx_final_model_catboost_calibrated_logodds12',
        'numx_final_model_catboost_calibrated_logodds_score',
        'numx_final_model_catboost_calibrated_logodds_score12',
        'numx_final_model_ml_pred_prob',
        'pd12',
        'scoreML',
        'scoreML_cut']
    
    return {k: resIN[k] for k in output_cols}
