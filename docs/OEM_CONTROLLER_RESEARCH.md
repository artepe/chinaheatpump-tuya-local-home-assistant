# OEM comparison notes

DOCUMENTED only within the cited product or publication. No OEM identity or firmware equivalence was established.

* [Mango service table](https://www.dilynakotle.cz/data/files/navod_tepelne-cerpadlo-2a.pdf#page=26) separates sensor selection from target behaviour. See [mapping](CONTROL_MODE_MAPPING.md).
* [Guangdong THETA](https://therata.com.cn/) lists [water system controller hardware](https://www.therata.com.cn/index.php?id=82). Product capability cannot decode the Mango profile.
* [Guangzhou Yinglian controller](https://www.manuallib.com/download/GUANGZHOU-ELECTRONIC-TECHNOLOGY-AIR-CONDITIONER-CONTROLLER-MANUAL.PDF) discusses temperature regulation and staged capacity control in section 7.3. Stage timing is a comparison case only.
* [CN113669966A](https://patents.google.com/patent/CN113669966A/en) motivates comparing water temperature signals. [CN120667872A](https://patents.google.com/patent/CN120667872A/en) concerns loading across multiple modules. [WO2025123797A1](https://patents.google.com/patent/WO2025123797A1/en) concerns series units. Neither multi-unit architecture establishes a single compressor speed law.
* [SPRSUN with CAREL](https://sklep.sole-mio.pl/upload/663c9dd9338409.45500238.pdf#page=26), [PHNIX catalogue](https://www.phnix-e.com/upfiles/202104/21/1618992610_99e.pdf#page=11) and [AXEN pool controller](https://manuals.plus/m/356947defcca9f93946fb8f77477a092bf5c54551f6200b8bac27cbe64b7a243_optim.pdf#page=15) were comparison leads. No matching register table was verified.

Search terms included 加载温差, 卸载温差, 能调周期, 降频, FreqPreSub and SpeedDownDly. A valid crosswalk would require matching adjacent IDs, firmware revision, scale and observed behaviour.
