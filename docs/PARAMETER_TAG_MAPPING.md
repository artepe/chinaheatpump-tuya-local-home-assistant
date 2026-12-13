# Parameter metadata across 770 routes

The profile documents the fields. Their encoding is unresolved. Counts exclude placeholders.
Tag 1 with flags 65 includes Cool Ctrl Cpst (verified divisor 10), Heat Ctrl Cpst, both heating and cooling load pairs and compensation labels. Heat Set Temp has tag 1 with flags 0. No blanket conversion is supported.
Tag 8 groups speed labels. Tag 14 includes minute fields but also Unit Type. Tag 15 groups delays, control periods and protection timers. Minutes and seconds respectively remain hypotheses. Neither field authorizes writing.
All 134 negative-capable ranges have bit 6 set, but 724 records have that bit. None of the 124 bit-7 records has a negative lower bound. These observations cannot decode permissions or signedness.

## tag_raw

|Value|Count|Negative lower|Fixed range|Examples|
|---|---|---|---|---|
|0|101|30|3|Control Mode, DHW Dual Mode, Unit Number, BMS Addr, Motor Code|
|1|207|95|0|Cool Set Temp, Heat Set Temp, DHW Set Temp, Auto Set Temp, Duty Set HT.|
|3|7|0|0|Cu.Dete. Dly, Motor Rate Cur, Ele.Grid Cur. Max, Mac Open Cur. Min , Cur. Limit Diff|
|4|47|0|0|Duty Fun En, HT.2-WAY.INTLK, Lock Screen, END.PUMP.EN, Defr_C.E.P|
|5|28|2|0|Comp. LP, Comp. HP, Fan Overload, Water Flow, Power Err|
|6|48|0|0|PUMP.MODE, SpeedPercent, Pwm_Init, Pwm_Coef, FreqCpstCoef|
|7|6|0|0|Control Mode, PM Max Freq, PM Min Freq, Motor Rate Freq, Invt Turn F|
|8|97|3|0|Manual RPS, FreqPreSub, Min RPS, Max RPS, C.Rated RPS|
|9|27|0|0|FanMaxCool, FanMinCool, Fan M.Speed, FanMaxHeat, FanMinHeat|
|11|2|0|0|M.EEV StepMode, S.EEV StepMode|
|12|2|0|0|M.EEV StepRate, S.EEV StepRate|
|13|10|0|0|Silent Bgn Hour, Silent End Hour, Duty On Hour, Duty Off Hour, Steri. On Hour|
|14|49|0|0|Silent Bgn Min, Silent End Min, Duty On Min., Duty Off Min., Max Run Time|
|15|61|2|0|Egy Ctrl Period, FourV.OpenDly, FourV.OffDly, Comp.Protect, Hold Time|
|16|15|1|0|M.EEV Max step, M.Manual Steps, S.EEV Enable, S.EEV Max Step, S.Manual Steps|
|17|3|0|0|Refrige.Type, Motor Rate Volt, Invt Max Out.V|
|18|1|0|0|Four-way Valve|
|19|2|0|0|LP Sensor Type, HP Sensor Type|
|20|1|0|0|FixFanSet|
|21|1|0|0|BMS Format|
|22|7|1|0|BMS BaudRate, MIN Traffic Limit, Flow Sensor Range Min, Flow Sensor Range Max, PUMPf Set Flow 1|
|24|1|0|0|AntiIceSet|
|25|1|0|0|Remote Type|
|26|1|0|0|Control Cyc.|
|27|1|0|0|Power Mode|
|28|1|0|0|Mac Model|
|29|1|0|0|Dfr.Time Cnt|
|30|1|0|0|FreqFanSet|
|31|1|0|0|FreqSpeedCtrl|
|32|1|0|0|DO3_Selfdef|
|33|1|0|0|DO5_Selfdef|
|34|1|0|0|DO7_Selfdef|
|35|1|0|0|DO1_Selfdef|
|36|1|0|0|RemoteOnoff|
|37|1|0|0|Current Type|
|39|1|0|0|DfrStopCm. V|
|40|1|0|0|Mode Silent|
|41|1|0|0|S.Start.M|
|42|1|0|0|Fcu.Mode.Set|
|43|1|0|0|Obj.Egy.Cpst|
|44|1|0|0|Alarm Sound Set|
|45|1|0|0|Device Type|
|46|1|0|0|Chassis Heater|
|47|1|0|0|EEV EVI JOINT|
|48|1|0|0|Steri. On Day|
|49|1|0|0|Debug Set.|
|50|2|0|0|COOL_CURVE, HEAT_CURVE|
|51|1|0|0|PUMPF.Ctrl|
|52|1|0|0|TACtSet|
|53|1|0|0|SMART_GRID_CFG|
|54|1|0|0|DI4_Selfdef|
|55|1|0|0|DI6_Selfdef|
|56|1|0|0|DISPLAY.LOGO|
|57|1|0|0|Pumpf.DebugRate|
|58|1|0|0|Flow Sensor Type|
|59|1|0|0|Out_DO1_Selfdef|
|60|1|0|0|DO4_Selfdef|
|61|1|0|0|Language Option|
|62|1|0|1|DO9_Selfdef|
|63|1|0|0|Fac_Pass_Word_Set|
|64|1|0|0|ERR_AC_FLUX_SET|
|65|1|0|0|AHS|
|66|1|0|0|Idu_Odu_Type|
|67|1|0|0|FreqPmfSet|
|68|1|0|1|DI7_Selfdef|
|70|1|0|0|DO7_Selfdef|
|71|1|0|0|DO8_Selfdef|
|72|1|0|0|Eev.Preopen.Arith|

## flags_raw

|Value|Count|Negative lower|Fixed range|Examples|
|---|---|---|---|---|
|0|15|0|0|Heat Set Temp, Auto Set Temp, Silent Bgn Hour, Silent Bgn Min, Silent End Hour|
|4|3|0|1|Cool Set Temp, DHW Set Temp, DHW Dual Mode|
|5|3|0|0|Calcu.Period, Calcu.Period, Calcu.Period|
|36|4|0|0|Logo On Hour, Logo On Min., Logo Off Hour, Logo Off Min.|
|48|3|0|0|EAH1 POWER, IDLE POWER, OTHER RUN POWER|
|52|1|0|0|EAH_GEAR|
|64|20|5|0|Unit Number, DHW Diff, FourV.OpenDly, FourV.OffDly, A Heater Env|
|65|18|18|0|Cool Ctrl Cpst, Heat Ctrl Cpst, H.Eng Load D, H.Eng Unload D, C.Eng Load D|
|68|2|0|0|PUMP_INTER_ON_TIME, PUMP_INTER_OFF_TIME|
|77|2|0|0|Freq.Max.Load.T, Freq.Blockage.T|
|78|1|0|0|Freq.Max.Cur.Lmt|
|80|409|80|0|Cool Time Min, Heat Time Min, DHW Time Max, H.Pump Set Temp, All Comp Diff|
|81|56|19|0|P Coef., ColdFanEnv. Dif, ColdFanWing Dif, HeatFanEnv. Dif, HeatFanWing Dif|
|82|7|2|0|FanEcoAdj, FanStrongAdj, FanStdAdj, CAP_EVI_COEF, CAP_INTE_COEF|
|84|76|8|1|SpeedDownDly, CM_MODEL_ID, EC fan Code, EcFanAddr, EcMinSpeed|
|85|15|1|0|AV Freq Inc Coef, AV Freq Red Coef, Freq Lim V Coef, M.OH ExhEX Cpst, I Coef.|
|86|7|1|0|CoolFanSpeed adj, PM Max Freq, PM Min Freq, Motor Power(KW), Motor Rate Freq|
|88|4|0|0|Motor Code, Min RPS, Max RPS, StartFreq|
|128|9|0|0|Power Mode, Mode Silent, Duty Fun En, Alarm Sound Set, PUMP.MODE|
|132|2|0|0|Lock Screen, Defr_C.E.P|
|136|3|0|1|Control Mode, HT.2-WAY.INTLK, END.PUMP.EN|
|164|1|0|0|LED Logo En|
|176|2|0|0|PUMPret Enable, TWout2_SENSOR|
|192|23|0|0|00#Unit, Mac Model, Remote Type, Control Cyc., Shutdown Rem|
|196|10|0|0|01#Unit, 02#Unit, 03#Unit, 04#Unit, 05#Unit|
|200|2|0|0|RemoteOnoff, SMART_GRID_CFG|
|208|49|0|0|Unit Type, Refrige.Type, Four-way Valve, Trans Use, Device Type|
|212|15|0|1|EEV Reoil Step Start, Pumpf.DebugRate, Fac_Pass_Word_Set, Language Option, FreqPmfSet|
|216|6|0|0|DO4_Selfdef, DO3_Selfdef, DO5_Selfdef, DO7_Selfdef, DO1_Selfdef|
|220|2|0|1|Eev.Preopen.Arith, DO9_Selfdef|
