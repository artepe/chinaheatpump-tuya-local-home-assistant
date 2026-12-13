# Heating demand thresholds

INFERRED. 0x03B5 and 0x03B6 may set thresholds for increasing and decreasing output. Their (1,65) metadata pair supports testing a divisor of 10. Raw 30 could encode 3.0 controller units. The sign convention, physical unit, derivative input, filtering and reference are UNKNOWN. Equal positive values need not imply a symmetric deadband.

Compare signed changes of requested speed against target minus inlet and target minus outlet separately. Segment on setpoint, defrost, external limits and configuration. Include matched periods with no movement. Distinguish a ramp passing through a threshold from its onset. In one observed ramp the inlet was near target while outlet was several degrees higher. This weakens a simple instantaneous 3 K inlet-error explanation. Crossing alone cannot identify the sensor.
