# Mango Tuya Local

Home Assistant -integraatio lukee lämpöpumpun tietoja paikallisesti Tuya 3.5 -yhteydellä. Se sisältää 770 parametria 17 ryhmässä. Näistä 46 kuuluu WorkingFreq-taulukoihin. Käynnistys ja tavallinen lukeminen eivät muuta pumpun asetuksia.

## Asennus

Lisää tämä GitHub-repositorio HACSissa omaksi **Integration**-tyypin lähteeksi, lataa integraatio ja käynnistä Home Assistant uudelleen. Voit myös kopioida kansion `custom_components/mango_tuya_local` Home Assistantin `custom_components`-kansioon.

Valitse **Asetukset → Laitteet ja palvelut → Lisää integraatio → Mango Tuya Local**. Anna pumpun IP-osoite, Tuya-laitetunnus ja paikallinen avain. Voit päivittää yhteystiedot myöhemmin määrittämällä integraation uudelleen.

### Tunnusten tuonti aiemmasta Pi-istunnosta

Jos käytät aiempaa tutkimusistuntoa, aja seuraavat komennot ladatun repositorion kansiossa samassa Terminal & SSH -ympäristössä. Korvaa esimerkkiosoite pumpun osoitteella. Tarkista asennuksen tulos ennen uudelleenkäynnistystä.

```bash
python3 tools/install_local.py
/tmp/mango-tuya/bin/python tools/import_pi_session.py --host 192.0.2.10
ha core restart
```

Valitse lisäyksessä **Käytä Pi-istunnosta tuotuja tunnuksia**. Integraatio poistaa väliaikaisen tunnustiedoston onnistuneen lisäyksen jälkeen. Pidä tunnukset ja omat varmuuskopiot poissa GitHubista.

## Mango Control

Avaa sivupalkista **Mango Control**. Päivityksen jälkeen lataa sivu uudelleen. Haku kattaa kaikki ryhmät. WorkingFreq-ryhmässä voit suodattaa lämmityksen ja jäähdytyksen taulukoita.

Integraatio luo 769 numerokenttää, yhden valintakentän, kolme anturia ja päivityspainikkeen eli 774 entiteettiä. SYS Para 2 -ryhmän 34 bak-riviä jäävät pois. Ensimmäinen luku tapahtuu taustalla. Kenttä on poissa käytöstä, kunnes sen koko ryhmä on luettu.

- **Inferred** tarkoittaa nimen perusteella pääteltyä toimintoa.
- **Unverified** tarkoittaa, että toiminto on vielä selvittämättä.
- **Verified options** koskee vain varmennettuja valintakoodeja. Alarm Sound Set -kentässä tunnetaan Sound On ja Once 10sec.
- Cool Ctrl Cpst näyttää raaka-arvon 1 muodossa 0,1. Muut numerokentät näyttävät raaka-arvon. Samankaltainen nimi tai tunniste ei yksin vahvista skaalausta.

Power Mode -kentän 0x036C valintakoodeja ei ole vahvistettu. Vanhojen Modbus-komentosarjojen numerot eivät riitä tunnistamaan tämän kentän Auto-, Standard- tai Powerful-valintaa.

## Lukeminen ja yhteyskatkot

Oletusväli on 30 sekuntia. Voit valita 15–300 sekuntia. Jokaisella kierroksella luetaan tila ja yksi parametriryhmä. **Refresh all parameters** pyytää koko kartan päivitystä. Tarkista yksittäisen kentän vastaanottoaika attribuutista `data_received_at`.

Tilakysely odottaa varsinaista vastausta kuittauksen jälkeen kolme sekuntia. Epäonnistunut kysely uusitaan kerran uudella yhteydellä. Lyhyen katkon aikana **Reconnecting / last confirmed values** tarkoittaa, että näytöllä ovat viimeksi vahvistetut arvot. Ne säilyvät enintään `min(120, lukuväli × 3 + 10)` sekuntia. Pidemmässä katkossa vanhentuneet tiedot merkitään tilaan `unavailable`. Epäonnistunut ryhmä luetaan uudelleen seuraavalla kierroksella.

## Kirjoitukset ja takaisinluku

Kirjoittaminen on oletuksena pois käytöstä. Asetus löytyy kohdasta **Asetukset → Laitteet ja palvelut → Mango Tuya Local → Määritä → Salli parametrien kirjoittaminen**. Kun lupa on päällä, myös Home Assistantin automaatiot voivat kutsua numerokenttien ja valintojen toimintoja. Tarkista automaatiot ja ota varmuuskopio ennen luvan antamista.

Mango Control lähettää muutoksen vasta kentän **Apply**-painikkeesta. Integraatio lukee ensin ryhmän uudelleen ja tarkistaa tunnisteen, paikan sekä laitteen ilmoittamat rajat. Kiinteä väli 3–3 ei salli muutosta. Rajat eivät takaa turvallisuutta. Jos arvo on jo pyydetty, uutta kirjoitusta ei tarvita.

Kirjoituksen jälkeen integraatio lukee arvon uudelleen. Näkymä kertoo, vastaako Home Assistantin näyttämä arvo pyyntöä. Takaisinluku ei vahvista parametrin vaikutusta. Älä muokkaa samaa kenttää toisesta sovelluksesta samanaikaisesti.

Jos vahvistus epäonnistuu, integraatio yrittää palauttaa alkuarvon. Virhe kertoo parametrin ja alkuperäisen raaka-arvon, jos palautusta ei voida vahvistaa. Sähkö- tai yhteyskatko voi estää palautuksen. Tarkista todellinen arvo yhteyden palauduttua.

[Paneelin ohje](docs/DASHBOARD.md) · [Parametrit](docs/PARAMETERS.md) · [Modulointitutkimus](docs/MODULATION_RESEARCH.md) · [Tekniset tiedot](README.md)
