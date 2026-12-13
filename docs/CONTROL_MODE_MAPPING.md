# Control mode mapping

[Older service table, p. 26](https://www.dilynakotle.cz/data/files/navod_tepelne-cerpadlo-2a.pdf#page=26) DOCUMENTED for that generation only. A05 uses 0 outlet, 1 inlet, 2 tank. A12 uses 0 without and 1 with frequency reduction upon reaching target.

On this profile User Control Mode 0x0367 is fixed at 3. SYS 0x03A0 spans 0–1. Neither directly represents all three A05 codes. A12 is one possible meaning for SYS, but the same domain fits a two-sensor selector. Control Cyc. 0x039C has five possible raw values. No validated counterpart was located. Compare repeated target crossings with stable setpoint and simultaneous inlet/outlet readings. Independent tank data is required to discriminate tank control. Leave all selectors unchanged.
