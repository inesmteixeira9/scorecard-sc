SELECT DISTINCT 
         dadosUltDecisao.OrderID, 
         dadosUltDecisao.OrderID as ExternalID, 
         tbl_Guardean_Saida.verWorkflow AS saida_Workflow,
         tbl_Guardean_dadosPedido.dtCarregamento as dadosPedido_dtCarregamento,
         ----------------------------------            
         DSTI_ValRend_1Tit as saida_DSTI_ValRend_1Tit,
         tbl_Guardean_dadosCli2.rendimentos + tbl_Guardean_dadosCli2.outrosRendimentos as saida_DSTI_ValRend_2Tit,
         ----------------------------------
         tbl_Guardean_dadosCli1.codCliente as dadosCli1_codCliente, 
         tbl_Guardean_dadosCli1.dtNascimento as dadosCli1_dtNascimento, 
         tbl_Guardean_dadosCli1.outrosRendimentos as dadosCli1_outrosRendimentos, 
         tbl_Guardean_dadosCli1.rendimentos as dadosCli1_rendimentos, 
         ----------------------------------
         tbl_Guardean_dadosCli2.codCliente as dadosCli2_codCliente, 
         tbl_Guardean_dadosCli2.dtNascimento as dadosCli2_dtNascimento,
         tbl_Guardean_dadosCli2.outrosRendimentos as dadosCli2_outrosRendimentos, 
         tbl_Guardean_dadosCli2.rendimentos as dadosCli2_rendimentos,
         ----------------------------------
         tbl_Guardean_dadosICC1.var03 as dadosICC1_var03,
         tbl_Guardean_dadosICC1.var20 as dadosICC1_var20,
         tbl_Guardean_dadosICC1.var21 as dadosICC1_var21,
         tbl_Guardean_dadosICC1.var23 as dadosICC1_var23,
         tbl_Guardean_dadosICC1.var24 as dadosICC1_var24,
         ----------------------------------
         tbl_Guardean_dadosICC2.var03 as dadosICC2_var03,
         tbl_Guardean_dadosICC2.var20 as dadosICC2_var20,
         tbl_Guardean_dadosICC2.var21 as dadosICC2_var21,
         tbl_Guardean_dadosICC2.var23 as dadosICC2_var23,
         tbl_Guardean_dadosICC2.var24 as dadosICC2_var24,
         ----------------------------------
         tbl_Guardean_cRCCli1.var02 as cRCCli1_var02,
         tbl_Guardean_cRCCli1.var03 as cRCCli1_var03,
         tbl_Guardean_cRCCli1.var04 as cRCCli1_var04,
         tbl_Guardean_cRCCli1.var07 as cRCCli1_var07,
         tbl_Guardean_cRCCli1.var10 as cRCCli1_var10,
         tbl_Guardean_cRCCli1.var11 as cRCCli1_var11,
         tbl_Guardean_cRCCli1.var12 as cRCCli1_var12,
         tbl_Guardean_cRCCli1.var14 as cRCCli1_var14,
         tbl_Guardean_cRCCli1.var15 as cRCCli1_var15,
         tbl_Guardean_cRCCli1.var16 as cRCCli1_var16,
         tbl_Guardean_cRCCli1.var17 as cRCCli1_var17,
         tbl_Guardean_cRCCli1.var18 as cRCCli1_var18,
         tbl_Guardean_cRCCli1.var20 as cRCCli1_var20,
         tbl_Guardean_cRCCli1.var21 as cRCCli1_var21,
         ----------------------------------
         tbl_Guardean_cRCCli2.var02 as cRCCli2_var02,
         tbl_Guardean_cRCCli2.var03 as cRCCli2_var03,
         tbl_Guardean_cRCCli2.var04 as cRCCli2_var04,
         tbl_Guardean_cRCCli2.var07 as cRCCli2_var07,
         tbl_Guardean_cRCCli2.var10 as cRCCli2_var10,
         tbl_Guardean_cRCCli2.var11 as cRCCli2_var11,
         tbl_Guardean_cRCCli2.var12 as cRCCli2_var12,
         tbl_Guardean_cRCCli2.var14 as cRCCli2_var14,
         tbl_Guardean_cRCCli2.var15 as cRCCli2_var15,
         tbl_Guardean_cRCCli2.var16 as cRCCli2_var16,
         tbl_Guardean_cRCCli2.var17 as cRCCli2_var17,
         tbl_Guardean_cRCCli2.var18 as cRCCli2_var18,
         tbl_Guardean_cRCCli2.var20 as cRCCli2_var20,
         tbl_Guardean_cRCCli2.var21 as cRCCli2_var21,
         
         --tbl_Guardean_dadosPedidoFEC.PropRTits
         0 AS rej12m,
         
         tbl_Guardean_cRCCli1.var01 as cRCCli1_var01,
         tbl_Guardean_dadosCli1.tipoHabitacao as dadosCli1_tipoHabitacao,
         tbl_Guardean_dadosCli1.tipoProfissao as dadosCli1_tipoProfissao,
         tbl_Guardean_dadosICC1.var01 as dadosICC1_var01,
         tbl_Guardean_dadosPV.canalNegocio as dadosPV_canalNegocio,
         tbl_Guardean_dadosICC1.var05 as dadosICC1_var05,
         tbl_Guardean_dadosICC1.var06 as dadosICC1_var06,
         tbl_Guardean_dadosICC1.var07 as dadosICC1_var07,
         tbl_Guardean_dadosICC1.var12 as dadosICC1_var12,
         tbl_Guardean_dadosICC1.var13 as dadosICC1_var13,
         tbl_Guardean_dadosICC1.var14 as dadosICC1_var14,
         tbl_Guardean_dadosICC1.var15 as dadosICC1_var15,
         tbl_Guardean_dadosICC1.var17 as dadosICC1_var17,
         tbl_Guardean_dadosICC1.var28 as dadosICC1_var28,
         ----------------------------------
         tbl_Guardean_cRCCli2.var01 as cRCCli2_var01,
         tbl_Guardean_dadosCli2.tipoHabitacao as dadosCli2_tipoHabitacao,
         tbl_Guardean_dadosCli2.tipoProfissao as dadosCli2_tipoProfissao,
         tbl_Guardean_dadosICC2.var01 as dadosICC2_var01,
         tbl_Guardean_dadosICC2.var05 as dadosICC2_var05,
         tbl_Guardean_dadosICC2.var06 as dadosICC2_var06,
         tbl_Guardean_dadosICC2.var07 as dadosICC2_var07,
         tbl_Guardean_dadosICC2.var12 as dadosICC2_var12,
         tbl_Guardean_dadosICC2.var13 as dadosICC2_var13,
         tbl_Guardean_dadosICC2.var14 as dadosICC2_var14,
         tbl_Guardean_dadosICC2.var15 as dadosICC2_var15,
         tbl_Guardean_dadosICC2.var17 as dadosICC2_var17,
         tbl_Guardean_dadosICC2.var28 as dadosICC2_var28,
         ----------------------------------
         tbl_Guardean_dadosCli3.codCliente as dadosCli3_codCliente, 
         tbl_Guardean_dadosCli3.dtNascimento as dadosCli3_dtNascimento, 
         ----------------------------------
         tbl_Guardean_cRCCli3.var01 as cRCCli3_var01, 
         tbl_Guardean_cRCCli3.var02 as cRCCli3_var02, 
         tbl_Guardean_cRCCli3.var03 as cRCCli3_var03, 
         tbl_Guardean_cRCCli3.var04 as cRCCli3_var04, 
         tbl_Guardean_cRCCli3.var07 as cRCCli3_var07, 
         ----------------------------------
         tbl_Guardean_dadosCli3.tipoHabitacao as dadosCli3_tipoHabitacao,
         tbl_Guardean_dadosCli3.tipoProfissao as dadosCli3_tipoProfissao,
         tbl_Guardean_dadosICC3.var01 as dadosICC3_var01,
         tbl_Guardean_dadosICC3.var03 as dadosICC3_var03,
         tbl_Guardean_dadosICC3.var05 as dadosICC3_var05,
         tbl_Guardean_dadosICC3.var06 as dadosICC3_var06,
         tbl_Guardean_dadosICC3.var07 as dadosICC3_var07,
         tbl_Guardean_dadosICC3.var12 as dadosICC3_var12,
         tbl_Guardean_dadosICC3.var13 as dadosICC3_var13,
         tbl_Guardean_dadosICC3.var14 as dadosICC3_var14,
         tbl_Guardean_dadosICC3.var15 as dadosICC3_var15,
         tbl_Guardean_dadosICC3.var17 as dadosICC3_var17,
         tbl_Guardean_dadosICC3.var28 as dadosICC3_var28
              
    
     FROM dadosUltDecisao
     LEFT JOIN tbl_Guardean_Saida ON dadosUltDecisao.OrderID = tbl_Guardean_Saida.OrderID

     LEFT JOIN tbl_Guardean_dadosPedido ON dadosUltDecisao.OrderID = tbl_Guardean_dadosPedido.OrderID
     LEFT JOIN tbl_Guardean_dadosPV ON dadosUltDecisao.OrderID = tbl_Guardean_dadosPV.OrderID
     LEFT JOIN tbl_Guardean_dadosBem ON dadosUltDecisao.OrderID = tbl_Guardean_dadosBem.OrderID
     LEFT JOIN tbl_Guardean_dadosPedidoFEC ON dadosUltDecisao.OrderID = tbl_Guardean_dadosPedidoFEC.OrderID
     LEFT JOIN tbl_Guardean_dadosCli1 ON dadosUltDecisao.OrderID = tbl_Guardean_dadosCli1.OrderID
     LEFT JOIN tbl_Guardean_dadosCli2 ON dadosUltDecisao.OrderID = tbl_Guardean_dadosCli2.OrderID
     LEFT JOIN tbl_Guardean_dadosCli3 ON dadosUltDecisao.OrderID = tbl_Guardean_dadosCli3.OrderID
     
     LEFT JOIN tbl_Guardean_dadosICC1 ON dadosUltDecisao.OrderID = tbl_Guardean_dadosICC1.OrderID
     LEFT JOIN tbl_Guardean_dadosICC2 ON dadosUltDecisao.OrderID = tbl_Guardean_dadosICC2.OrderID
     LEFT JOIN tbl_Guardean_dadosICC3 ON dadosUltDecisao.OrderID = tbl_Guardean_dadosICC3.OrderID
     
     LEFT JOIN tbl_Guardean_cRCCli1 ON dadosUltDecisao.OrderID = tbl_Guardean_cRCCli1.OrderID
     LEFT JOIN tbl_Guardean_cRCCli2 ON dadosUltDecisao.OrderID = tbl_Guardean_cRCCli2.OrderID
     LEFT JOIN tbl_Guardean_cRCCli3 ON dadosUltDecisao.OrderID = tbl_Guardean_cRCCli3.OrderID
     
     LEFT JOIN tbl_Guardean_bureauIntCli1 ON dadosUltDecisao.OrderID = tbl_Guardean_bureauIntCli1.OrderID
     LEFT JOIN tbl_Guardean_bureauIntCli2 ON dadosUltDecisao.OrderID = tbl_Guardean_bureauIntCli2.OrderID
     
     WHERE (tbl_Guardean_dadosPV.codSupervisor NOT IN (390,391,392,220,251) 
AND tbl_Guardean_dadosPedido.dtCarregamento BETWEEN ? AND ?
     AND tbl_Guardean_dadosPV.canalNegocio IN ('A','L','D') 
     AND tbl_Guardean_dadosBem.codBem IN (9000, 9900, 9200) 
     AND tbl_Guardean_dadosCli1.tipoCliente = 'P' ) 
    OR (tbl_Guardean_dadosPV.codSupervisor NOT IN (390,391,392,220,251) 
     AND tbl_Guardean_dadosPV.canalNegocio IN ('D') 
     AND  NOT (tbl_Guardean_dadosBem.codBem < 6000 
     OR tbl_Guardean_dadosBem.codBem = 8000 
     OR tbl_Guardean_dadosBem.codBem IN (9000, 9900, 9200)) 
     AND tbl_Guardean_dadosCli1.tipoCliente = 'P')