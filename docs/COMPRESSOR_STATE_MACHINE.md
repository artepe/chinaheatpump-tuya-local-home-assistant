# Observable phases

INFERRED descriptions. There is no decoded state register. Split records at communications gaps. Report interval bounds at sample times. Exclude defrost, faults and setpoint steps from normal heating.

|Phase|Observable start|End or ambiguity|
|---|---|---|
|START|Actual speed rises from zero|First stable tracking or sustained ramp|
|BOOST|High demand during early rise|Demand falls or stabilizes. Distinct firmware mode unknown|
|LOAD|Positive target steps|Flat or declining target|
|HOLD|Target stays within measurement tolerance|Target departs band|
|UNLOAD|Negative target steps|Stable target, rebound or stop|
|MINIMUM RUN candidate|Repeated lower envelope in comparable conditions|Demand increases, defrost or stop. Can overlap HOLD|
|STOP|Actual zero, check relay and power|Actual speed resumes|

One observed cycle lasted about 186 minutes. A descending target reached 34.5 RPS, remained within 0.1 RPS for about 13.5 minutes and briefly rose. Defrost followed later. Actual speed reached zero about 15 s after the first observed defrost-off sample. A residual target of 15 during stop is insufficient evidence of running. Code 7 near stop has no verified interpretation.
