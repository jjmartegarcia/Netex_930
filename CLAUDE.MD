# NeTEx 9.3.0 - HTM Voertuigenexport Guide

## Overzicht
Dit document beschrijft de NeTEx 9.3.0 standaard voor voertuigenexport binnen het Nederlandse openbaar vervoer, specifiek voor HTM Datalab Techniek. HTM is verantwoordelijk voor de levering van voertuig- en voertuigprofieldata conform de BISON/DOVA standaarden.

**Versie**: NeTEx-NL 9.3.0 (release 5 juni 2025)
**Beheerder**: Platform BISON onder Samenwerkingsverband DOVA
**Licentie**: Creative Commons BY-ND 3.0 NL

---

## 📋 Verantwoordelijkheden HTM Datalab Techniek

Als HTM Datalab Techniek moeten jullie de volgende zaken opleveren:

### 1. **VehicleTypes** (Voertuigtypen)
Classificatie van voertuigtypes met technische specificaties en capaciteiten.

### 2. **Vehicles** (Individuele Voertuigen)
Concrete voertuiginstanties met kenteken en operationele nummers.

### 3. **Toegankelijkheidsinformatie**
Mobiliteits- en toegankelijkheidsfaciliteiten per voertuig(type).

---

## 🏗️ Technische Structuur

### XML Frame Hiërarchie
```
PublicationDelivery
└── CompositeFrame (TypeOfFrame: NL_VEHICLES)
    └── ResourceFrame (TypeOfFrame: NL_VEH_RESOURCE)
        ├── DataSource (HTM als databron)
        ├── ResponsibilitySets (Concessies)
        ├── Branding (Optioneel: R-Net, andere merken)
        ├── Operator (HTM als vervoerder)
        ├── VehicleTypes (Voertuigtypen)
        └── Vehicles (Voertuigen)
```

### Bestandslocaties
- **XSD Schemas**: `NeTEx-NL-9.3.0/xsd/netex-nl.xsd`
- **Voorbeeld XML**: `NeTEx-NL-9.3.0/xml/NeTEx_EBS_vehicleexport_20240308.xml`
- **Documentatie**: `docs/NL-NeTEx-voertuigenexport-v9.3.0.pdf`
- **Definities**: `docs/NL-NeTEx-elementdefinities-v9.3.0.pdf`

---

## 🚍 VehicleType - Te Leveren Elementen

### Verplichte Velden

| Element | Type | Beschrijving | Voorbeeld |
|---------|------|--------------|-----------|
| `id` | String | Unieke identifier | `NL:HTM:VehicleType:E18m` |
| `version` | String | Versienummer export | `20250114` |
| `Name` | String | Korte naam voertuigtype | `E18m`, `12m`, `Tram-3000` |
| `Description` | String | Uitgebreide beschrijving | `Elektrische gelede bus 18 meter` |
| `TypeOfFuel` | Enum | Brandstoftype | `electricity`, `diesel`, `hybridElectricDiesel` |
| `TransportMode` | Enum | Vervoersmodaliteit | `bus`, `tram`, `metro` |
| `Length` | Decimal | Lengte in meters | `18.0`, `12.0`, `32.0` |
| `LowFloor` | Boolean | Lage vloer | `true`, `false` |
| `HasLiftOrRamp` | Boolean | Heeft lift/oprijplank | `true`, `false` |

### PassengerCapacity (Capaciteit)

```xml
<PassengerCapacity id="NL:HTM:PassengerCapacity:E18m" version="20250114">
    <FareClass>any</FareClass>
    <TotalCapacity>125</TotalCapacity>
    <SeatingCapacity>45</SeatingCapacity>
    <StandingCapacity>80</StandingCapacity>
    <SpecialPlaceCapacity>2</SpecialPlaceCapacity>
    <PushchairCapacity>2</PushchairCapacity>
    <WheelchairPlaceCapacity>2</WheelchairPlaceCapacity>
</PassengerCapacity>
```

### Facilities (Toegankelijkheid)

#### MobilityFacilityList
Mogelijke waarden:
- `stepFreeAccess` - Instappen zonder treden
- `suitableForWheelchairs` - Geschikt voor rolstoelen
- `onboardAssistance` - Assistentie aan boord beschikbaar
- `boardingAssistance` - Instaphulp beschikbaar
- `lowFloor` - Lage vloer

#### VehicleAccessFacilityList
Mogelijke waarden:
- `manualRamp` - Handmatige oprijplank
- `automaticRamp` - Automatische oprijplank
- `wheelchairLift` - Rolstoellift
- `levelFloorAccess` - Gelijkvloerse toegang

### Toegankelijkheid Matrix

| VehicleAccessFacility | MobilityFacility | Toegankelijkheid |
|----------------------|------------------|------------------|
| `wheelchairLift` | `suitableForWheelchairs`, `onboardAssistance` | Met hulp van personeel |
| `manualRamp` | `suitableForWheelchairs` | Met beperkte hulp |
| `automaticRamp` | `stepFreeAccess`, `suitableForWheelchairs` | Zelfstandig |
| `levelFloorAccess` | `suitableForWheelchairs` | Zelfstandig |

### Branding (Optioneel)

```xml
<Branding id="NL:HTM:Branding:RNet" version="20250114">
    <Name>R-Net</Name>
</Branding>
```

Gebruik bij voertuigen met afwijkende kleurstelling (bijv. R-Net styling).

---

## 🚌 Vehicle - Te Leveren Elementen

### Verplichte Velden

| Element | Type | Beschrijving | Voorbeeld |
|---------|------|--------------|-----------|
| `id` | String | Unieke identifier | `NL:HTM:Vehicle:3001` |
| `version` | String | Versienummer export | `20250114` |
| `RegistrationNumber` | String | Kenteken | `BX-FH-01` |
| `OperationalNumber` | String | Grootwagennummer/treinstel | `3001` |
| `PrivateCode` | String | Vehicle number voor KV6 | `3001` |
| `OperatorRef` | Reference | Verwijzing naar HTM | `NL:HTM:Operator:HTM` |
| `VehicleTypeRef` | Reference | Verwijzing naar voertuigtype | `NL:HTM:VehicleType:E18m` |
| `ValidBetween` | Period | Geldigheidsperiode | FromDate + optioneel ToDate |
| `responsibilitySetRef` | Reference | Concessieverwijzing | Bijv. `NL:HTM:ResponsibilitySet:HTM-METRO` |

### Voorbeeld Vehicle

```xml
<Vehicle id="NL:HTM:Vehicle:3001" version="20250114"
         responsibilitySetRef="NL:HTM:ResponsibilitySet:HTM-TRAM">
    <ValidBetween>
        <FromDate>2023-01-01T00:00:00.000Z</FromDate>
    </ValidBetween>
    <RegistrationNumber>BX-FH-01</RegistrationNumber>
    <OperationalNumber>3001</OperationalNumber>
    <PrivateCode type="VehicleNumber">3001</PrivateCode>
    <OperatorRef ref="NL:HTM:Operator:HTM" version="20250114"/>
    <VehicleTypeRef ref="NL:HTM:VehicleType:Tram-3000" version="20250114"/>
</Vehicle>
```

---

## 📦 Complete XML Voorbeeld (HTM Template)

```xml
<?xml version="1.0" encoding="utf-8"?>
<PublicationDelivery xmlns="http://www.netex.org.uk/netex" version="ntx:1.1"
                     xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                     xsi:schemaLocation="http://www.netex.org.uk/netex ../xsd/netex-nl-geen-constraints.xsd">
    <PublicationTimestamp>2025-01-14T00:00:00Z</PublicationTimestamp>
    <ParticipantRef>HTM</ParticipantRef>
    <Description>HTM voertuigen export</Description>
    <dataObjects>
        <CompositeFrame id="NL:HTM:CompositeFrame:VehicleExport" version="20250114">
            <TypeOfFrameRef ref="NL:BISON:TypeOfFrame:NL_VEHICLES" version="9.3.0"/>
            <FrameDefaults>
                <DefaultCodespaceRef ref="NL:BISON:Codespace:HTM"/>
                <DefaultDataSourceRef version="20250114" ref="NL:HTM:DataSource:HTM"/>
                <DefaultSystemOfUnits>SiMetres</DefaultSystemOfUnits>
            </FrameDefaults>
            <frames>
                <ResourceFrame id="NL:HTM:ResourceFrame:1" version="20250114">
                    <TypeOfFrameRef version="9.3.0" ref="NL:BISON:TypeOfFrame:NL_VEH_RESOURCE"/>

                    <!-- DataSource -->
                    <dataSources>
                        <DataSource id="NL:HTM:DataSource:HTM" modification="new" version="20250114">
                            <Name>HTM</Name>
                            <ShortName>HTM</ShortName>
                            <Email>datalab@htm.nl</Email>
                        </DataSource>
                    </dataSources>

                    <!-- ResponsibilitySets (Concessies) -->
                    <responsibilitySets>
                        <ResponsibilitySet id="NL:HTM:ResponsibilitySet:HTM-TRAM" version="20250114">
                            <Name>Concessie HTM Tram</Name>
                            <roles>
                                <ResponsibilityRoleAssignment id="NL:HTM:responsibilityRoleAssignment:HTM-TRAM" version="20250114">
                                    <StakeholderRoleType>EntityLegalOwnership</StakeholderRoleType>
                                    <ResponsibleAreaRef nameOfRefClass="TransportAdministrativeZone"
                                                        version="any"
                                                        ref="NL:DOVA:TransportAdministrativeZone:HTM-TRAM"/>
                                </ResponsibilityRoleAssignment>
                            </roles>
                        </ResponsibilitySet>
                    </responsibilitySets>

                    <!-- Operator -->
                    <organisations>
                        <Operator id="NL:HTM:Operator:HTM" version="20250114">
                            <Name>HTM Personenvervoer</Name>
                            <ShortName>HTM</ShortName>
                        </Operator>
                    </organisations>

                    <!-- VehicleTypes -->
                    <vehicleTypes>
                        <VehicleType id="NL:HTM:VehicleType:Tram-3000" version="20250114">
                            <Name>Tram-3000</Name>
                            <Description>HTM Tram 3000-serie</Description>
                            <TypeOfFuel>electricity</TypeOfFuel>
                            <TransportMode>tram</TransportMode>
                            <capacities>
                                <PassengerCapacity id="NL:HTM:PassengerCapacity:Tram-3000" version="20250114">
                                    <FareClass>any</FareClass>
                                    <TotalCapacity>180</TotalCapacity>
                                    <SeatingCapacity>60</SeatingCapacity>
                                    <StandingCapacity>120</StandingCapacity>
                                    <SpecialPlaceCapacity>4</SpecialPlaceCapacity>
                                    <PushchairCapacity>2</PushchairCapacity>
                                    <WheelchairPlaceCapacity>2</WheelchairPlaceCapacity>
                                </PassengerCapacity>
                            </capacities>
                            <LowFloor>true</LowFloor>
                            <HasLiftOrRamp>false</HasLiftOrRamp>
                            <Length>32.0</Length>
                            <facilities>
                                <ServiceFacilitySet id="NL:HTM:ServiceFacilitySet:Tram-3000" version="20250114">
                                    <MobilityFacilityList>stepFreeAccess suitableForWheelchairs</MobilityFacilityList>
                                    <VehicleAccessFacilityList>levelFloorAccess</VehicleAccessFacilityList>
                                </ServiceFacilitySet>
                            </facilities>
                        </VehicleType>
                    </vehicleTypes>

                    <!-- Vehicles -->
                    <vehicles>
                        <Vehicle id="NL:HTM:Vehicle:3001" version="20250114"
                                 responsibilitySetRef="NL:HTM:ResponsibilitySet:HTM-TRAM">
                            <ValidBetween>
                                <FromDate>2020-01-01T00:00:00.000Z</FromDate>
                            </ValidBetween>
                            <RegistrationNumber>BX-FH-01</RegistrationNumber>
                            <OperationalNumber>3001</OperationalNumber>
                            <PrivateCode type="VehicleNumber">3001</PrivateCode>
                            <OperatorRef ref="NL:HTM:Operator:HTM" version="20250114"/>
                            <VehicleTypeRef ref="NL:HTM:VehicleType:Tram-3000" version="20250114"/>
                        </Vehicle>
                    </vehicles>
                </ResourceFrame>
            </frames>
        </CompositeFrame>
    </dataObjects>
</PublicationDelivery>
```

---

## ✅ Business Rules & Validatie

### 1. **Geen Partities**
Een voertuigenexport bevat ALTIJD alle voertuigen van een vervoerder. Er zijn geen partitieleveringen zoals bij dienstregelingen.

### 2. **Version Attributen**
- `version` van ResourceFrame = `version` van CompositeFrame
- Alle elementen (VehicleType, Vehicle, etc.) moeten een `version` attribuut hebben (verplicht sinds v9.3.0)
- Format: `YYYYMMDD` (bijv. `20250114`)

### 3. **Consistentie met Dienstregeling**
VehicleTypes uit voertuigenexport moeten consistent zijn met VehicleTypes uit dienstregelingexports.

### 4. **ID Conventies**
Prefix structuur: `NL:{OPERATOR}:{ELEMENTTYPE}:{LOKAAL_ID}`
- Voorbeeld: `NL:HTM:VehicleType:E18m`
- Voorbeeld: `NL:HTM:Vehicle:3001`

### 5. **Concessieverwijzingen**
ResponsibilitySet verwijst naar TransportAdministrativeZone uit DOVA-lijsten:
- Voor HTM bijvoorbeeld: `NL:DOVA:TransportAdministrativeZone:HTM-METRO`
- Voor HTM bijvoorbeeld: `NL:DOVA:TransportAdministrativeZone:HTM-TRAM`

### 6. **ValidBetween Periodes**
- `FromDate` is verplicht
- `ToDate` is optioneel (alleen als einddatum bekend is)
- Format: ISO 8601 met tijdzone (bijv. `2025-01-01T00:00:00.000Z`)

### 7. **OperationalNumber Hergebruik**
OperationalNumber moet uniek zijn binnen een Operator, maar mag hergebruikt worden voor een ander voertuig, twee jaar na uitfasering van het vorige voertuig met hetzelfde nummer.

---

## 🔄 Koppeling met Real-Time Data

### KV6/SIRI-VM Integratie
- **PrivateCode** wordt gebruikt voor koppeling in KV6 INIT berichten
- **OperationalNumber** is het grootwagennummer dat in real-time streams wordt gebruikt
- Bij afwijkend VehicleType t.o.v. planning: detecteerbaar via grootwagennummer

### VehicleType Afwijkingen
Als een ander VehicleType wordt ingezet dan gepland, kan dit worden vastgesteld doordat het VehicleType behorend bij het grootwagennummer in de real-time datastroom afwijkt van de planning.

---

## 📂 HTM Specifieke Voertuigtypes

### Aanbevolen Classificatie

| Modaliteit | TypeCode | Beschrijving | TypeOfFuel | Length |
|-----------|----------|--------------|------------|--------|
| Tram | `Tram-3000` | HTM Tram 3000-serie | `electricity` | 32.0 |
| Tram | `Tram-4000` | HTM Tram 4000-serie | `electricity` | 30.0 |
| Bus | `E12m` | Elektrische standaardbus | `electricity` | 12.0 |
| Bus | `E18m` | Elektrische gelede bus | `electricity` | 18.0 |
| Bus | `H12m` | Hybride standaardbus | `hybridElectricDiesel` | 12.0 |
| Metro | `SG3-Metro` | RandstadRail metro | `electricity` | 39.4 |

---

## 🛠️ Implementatie Checklist

### Voorbereiding
- [ ] Inventariseer alle HTM voertuigen (tram, bus, metro)
- [ ] Groepeer voertuigen in logische VehicleTypes
- [ ] Verzamel technische specificaties per type:
  - Capaciteiten (zit/sta/rolstoel/kinderwagen)
  - Afmetingen (lengte, breedte, hoogte)
  - Brandstoftype
  - Toegankelijkheidsfaciliteiten
- [ ] Bepaal branding/kleurstellingen (R-Net, standaard HTM)

### Data Verzameling
- [ ] Kentekens (RegistrationNumber)
- [ ] Grootwagennummers (OperationalNumber)
- [ ] Vehicle numbers voor KV6 (PrivateCode)
- [ ] Indiensttredingsdata (ValidBetween FromDate)
- [ ] Concessietoewijzingen per voertuig

### XML Generatie
- [ ] Maak HTM DataSource element
- [ ] Definieer ResponsibilitySets voor HTM concessies
- [ ] Creëer Operator element voor HTM
- [ ] Genereer VehicleType elementen
- [ ] Genereer Vehicle elementen
- [ ] Valideer tegen XSD schema: `netex-nl-geen-constraints.xsd`

### Validatie & Publicatie
- [ ] XSD validatie geslaagd
- [ ] Business rules gecontroleerd
- [ ] Consistentie met dienstregeling geverifieerd
- [ ] Export naar BISON/DOVA platform

---

## 🔍 XSD Validatie

### Validatie Commando
```bash
# Met xmllint
xmllint --noout --schema NeTEx-NL-9.3.0/xsd/netex-nl-geen-constraints.xsd HTM_voertuigenexport.xml

# Of met constraints (strengere validatie)
xmllint --noout --schema NeTEx-NL-9.3.0/xsd/netex-nl-met-constraints.xsd HTM_voertuigenexport.xml
```

### Belangrijke Schema Bestanden
- `netex-nl.xsd` - Hoofdschema met frame definities (regel 17-18: voertuigkenmerken)
- `netex-nl-data.xsd` - Data type definities (VehicleTypeRef, VehicleMode, etc.)
- `netex-nl-met-constraints.xsd` - Met uniqueness constraints (regels 2694-2711: VehicleType constraints)

---

## 📚 Referentie Documentatie

### BISON/DOVA Documenten
1. **NL-NeTEx-voertuigenexport-v9.3.0.pdf** - Voertuigen export specificatie (dit document is gebaseerd hierop)
2. **NL-NeTEx-profielbeschrijving-v9.3.0.pdf** - Algemene profielbeschrijving
3. **NL-NeTEx-elementdefinities-v9.3.0.pdf** - Gedetailleerde element definities
4. **NL-NeTEx-dienstregelingexport-v9.3.0.pdf** - Dienstregeling specificatie (voor consistentie)

### Online Resources
- **BISON Website**: http://bison.dova.nu/standaarden/netex-nl
- **GitHub**: Change proposals en issue tracking
- **NeTEx EU Standard**: CEN NeTEx 1.3.1 / 2.0 (upstream)

### Voorbeelden in Repository
- `/NeTEx-NL-9.3.0/xml/NeTEx_EBS_vehicleexport_20240308.xml` - EBS voorbeeld (3 VehicleTypes, 5 Vehicles)
- `/NeTEx-NL-9.3.0/xml/NeTEx_HTM_test_20210301.xml` - HTM test export
- `/NeTEx-next/examples/functions/vehicle/` - Europese voorbeelden

---

## 🚨 Veelvoorkomende Fouten

### 1. **Ontbrekend Version Attribuut**
❌ Fout:
```xml
<VehicleType id="NL:HTM:VehicleType:E18m">
```

✅ Correct:
```xml
<VehicleType id="NL:HTM:VehicleType:E18m" version="20250114">
```

### 2. **Verkeerde ID Prefix**
❌ Fout:
```xml
<Vehicle id="HTM:Vehicle:3001" version="20250114">
```

✅ Correct:
```xml
<Vehicle id="NL:HTM:Vehicle:3001" version="20250114">
```

### 3. **TypeOfFrame Mismatch**
❌ Fout:
```xml
<ResourceFrame id="NL:HTM:ResourceFrame:1" version="20250114">
    <TypeOfFrameRef version="9.3.0" ref="NL:BISON:TypeOfFrame:NL_TT_BASELINE"/>
```

✅ Correct:
```xml
<ResourceFrame id="NL:HTM:ResourceFrame:1" version="20250114">
    <TypeOfFrameRef version="9.3.0" ref="NL:BISON:TypeOfFrame:NL_VEH_RESOURCE"/>
```

### 4. **Incomplete PassengerCapacity**
Zorg dat alle capacity velden zijn ingevuld, ook als de waarde 0 is.

### 5. **Toegankelijkheid Inconsistenties**
Combineer VehicleAccessFacility en MobilityFacility logisch volgens de toegankelijkheidsmatrix.

---

## 📞 Support & Contact

### HTM Intern
- **Team**: Datalab Techniek
- **Verantwoordelijkheid**: Voertuigdata levering

### BISON/DOVA Platform
- **Website**: http://bison.dova.nu
- **Email**: Zie BISON documentatie
- **Change Proposals**: Via GitHub procedures

### Technische Vragen
Raadpleeg de definitiedocumenten en XSD schema's. Voor interpretatie van standaard: BISON helpdesk.

---

## 📅 Versiegeschiedenis

| Versie | Datum | Wijziging |
|--------|-------|-----------|
| 9.3.0 | 05-2025 | Huidige versie - `version` attribuut verplicht, voertuigen in ResourceFrame |
| 9.2.4 | 12-2022 | Aanpassingen t.b.v. aansluiting EU XSD |
| 9.2.2 | 06-2021 | Aanpassingen t.b.v. NL voertuigen Profiel |
| 9.2.1 | 03-2021 | Voertuigkenmerken en voertuigen toegevoegd |

**Let op**: Versie 9.3.0 is NIET backwards compatible met 9.2.4 vanwege verplicht `version` attribuut.

---

## 🎯 Quick Start voor HTM

1. **Clone deze repository**
   ```bash
   git clone <repository-url>
   cd Netex_930
   ```

2. **Bekijk het EBS voorbeeld**
   ```bash
   cat NeTEx-NL-9.3.0/xml/NeTEx_EBS_vehicleexport_20240308.xml
   ```

3. **Kopieer en pas aan voor HTM**
   ```bash
   cp NeTEx-NL-9.3.0/xml/NeTEx_EBS_vehicleexport_20240308.xml HTM_voertuigenexport.xml
   # Pas aan: EBS → HTM, grootwagennummers, kentekens, etc.
   ```

4. **Valideer**
   ```bash
   xmllint --noout --schema NeTEx-NL-9.3.0/xsd/netex-nl-geen-constraints.xsd HTM_voertuigenexport.xml
   ```

5. **Publiceer naar BISON**
   - Upload via BISON portaal
   - Of via geautomatiseerde API (zie BISON docs)

---

*Dit document is gegenereerd op basis van NeTEx-NL 9.3.0 specificaties en aangepast voor HTM Datalab Techniek. Voor de meest actuele informatie, raadpleeg altijd de officiële BISON documentatie.*
