# scorecard-sc

The new PL model is based on a single scorecard. As for comparison, the previous model is segmented according to the bank seniority of the clients (Recent: at least one holder with existing exposure in the last 12 months versus Other) and for each of the two groups, a score is built according to the products held by obligors (obligors with auto, household equipment, or short channel). 

## Getting started


To clone, create a Personal Access Token (PAT) in settings / Access Token using role 'developer'.
On your local project dir run:

git clone https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-sc.git

When prompted, write your user and password is the PAT created.

To install internal package run:
pip install --no-deps --no-use-pep517 git+https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-tools.git


## Add your files

- [ ] [Create](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#create-a-file) or [upload](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#upload-a-file) files
- [ ] [Add files using the command line](https://docs.gitlab.com/ee/gitlab-basics/add-file.html#add-a-file-using-the-command-line) or push an existing Git repository with the following command:

```
cd existing_repo
git remote add origin https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-sc.git
git branch -M master
git push -uf origin master
```

## Reinstall scorecard-tools

pip install --upgrade --force-reinstall --no-deps --no-use-pep517 git+https://gitlab.devtools.awsdomain.crb/credibom/data-projects/mci/scorecard-tools.git


## Debug

To see logs from scorecard-tools set DEBUG=True in .env file.

## Usage

main(externalID, resIN)


resIN = {'OrderID': '2025.0012308508',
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
    'dadosCli2_NIFcliente': -99999,
    'numx_Cli12_CRC_cc_rev_max': 0.9539748953974896,
    'numx_Cli12_CRC_ValResp_CredPot_max': 297.0,
    'numx_Cli12_CRC_Cons_Cred_Perc_max': 0.5518839282860887,
    'numx_Cli12_CRC_Hab_Cred_Perc_max': 0.0,
    'numx_Cli12_Idade_sum': 40.312942770898786,
    'catx_Cli12_Rend_sum': '(1000.0, 1500.0]',
    'numx_ICC_Cli12_var23_max': 87.0,
    'numx_ICC_Cli12_var24_max': 0.0,
    'numx_ICC_Cli12_PSCs_max': 0.0,
    'numx_Cli12_Var_Exp_12m_max': 5864.879999999999,
    'Cli12RejApps12m': 0.0,
    'exclInsolvency': False,
    'exclWoff500': False,
    'exclWoff50': False,
    'exclHousing': False,
    'exclAge': False,
    'exclProfession': False,
    'exclOverdue50': False,
    'exclRenegotiated': False,
    'exclBadUs': False,
    'exclDEV': False,
    'numx_final_model_ml_pred_prob': 0.40684230020448603}
