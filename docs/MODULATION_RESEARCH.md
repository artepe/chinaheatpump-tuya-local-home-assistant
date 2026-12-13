# Modulation research

[Control modes](CONTROL_MODE_MAPPING.md) · [Thresholds](LOAD_UNLOAD_CONTROL.md) · [Phases](COMPRESSOR_STATE_MACHINE.md) · [Lower envelope](MINIMUM_POWER_RESEARCH.md) · [OEM references](OEM_CONTROLLER_RESEARCH.md)

One existing change of Egy Ctrl Period from 60 to 45 occurred during a downward ramp. Median observed target-change interval was 30.6 s before and 30.25 s after (79 and 22 intervals). Samples were quantized near 15 s. Compare the same run after other settings settled and before defrost, using consecutive changes within each setting, speeds at least 20, zero limit status, flow at least 10 L/min and intervals under 600 s. This does not demonstrate a 15 s reduction. Short steps also occurred before the change.

Read-only sequence for further work

1. Replicate period comparisons, stratified by starting speed and error.
2. Identify SYS control input, then Unload D and Load D separately.
3. Compare onset delay to SpeedDownDly and Control Cyc. Compare dwell to Hold Time and Min RSP Time. Look for an early step associated with FreqPreSub.
4. Stratify by LoadCpstRange and LoadCpstTime, Heat Min Speed, RunSpeed, HtDn and the three mode adjustments. Compare MotionPeriod and Calcu.Period with both request changes and actual tracking. Check controller gains last.
5. Compare complete cycles, starts per day, temperature error, output variance and metered energy at matched weather and storage conditions. Retain stops when heat demand is below available minimum capacity.

No write authorization follows from this analysis. The research allowlist is empty. Exclude test groups, protections, motor, oil management, PwmSpeedDly, defrost, frost and expansion valve service settings. A future trial requires independent approval, verified bounds, a fresh baseline, one change, device readback and a durable rollback record with retry and alerting. No autonomous writer is deployed.
