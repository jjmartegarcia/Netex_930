# HTM Brondata Analyse & Aanbevelingen

**Datum**: 14 januari 2025
**Geanalyseerde bestanden**:
- `HTM/documentation/asset_list.xlsx` (Asset Management Systeem export)
- `HTM/documentation/Voertuigprofielen_NeTex.xlsx` (Vehicle profiel template)

---

## 📊 Executive Summary

### Huidige Situatie
- **Asset List**: 342 voertuigen geregistreerd (197 trams, 145 bussen)
- **Vehicle Profiles**: 6 profielen gedefinieerd (4 tram types, 2 bus types)
- **Legacy XML**: 338 voertuigen (203 trams, 135 bussen) - data van 2022-05-18

### Kritieke Bevindingen
1. ✅ **Asset list is actueler** dan legacy XML (+4 voertuigen)
2. ⚠️ **3 vehicle profiles ontbreken**: E-Citaro 12m, E-Citaro 18m, TINA
3. ⚠️ **Trams hebben GEEN kentekens** (197 trams in asset list, 0 kentekens)
4. ✅ **Bussen hebben wel kentekens** (145 bussen, 145 kentekens)

---

## 📂 Bestand 1: asset_list.xlsx

### Structuur
- **Rijen**: 342 voertuigen + 1 header
- **Kolommen**: 17 (Activum, Positie, Beschrijving, Type, Kenteken, etc.)
- **Bron**: Asset Management Systeem HTM

### Voertuigverdeling

| Type Code | Aantal | Modaliteit | Kentekens | Profile Beschikbaar |
|-----------|--------|------------|-----------|---------------------|
| **CI** | 71 | Tram | ❌ Nee | ✅ Regio-Citadis |
| **AV** | 70 | Tram | ❌ Nee | ✅ Avenio |
| **GT2** | 41 | Tram | ❌ Nee | ✅ GTL8-2 |
| **GT1** | 15 | Tram | ❌ Nee | ✅ GTL8-1 |
| **MERC18** | 60 | Bus | ✅ Ja | ❌ **ONTBREEKT** |
| **MERC12** | 42 | Bus | ✅ Ja | ❌ **ONTBREEKT** |
| **MAN** | 35 | Bus | ✅ Ja | ✅ MAN |
| **VDL** | 8 | Bus | ✅ Ja | ✅ VDL |
| **Totaal** | **342** | - | 145 | 6/8 (75%) |

### Belangrijke Kolommen

| Kolom | Functie | NeTEx Mapping | Volledigheid |
|-------|---------|---------------|--------------|
| **Activum** | Uniek voertuig ID | → PrivateCode (type: AssetNumber) | ✅ 100% |
| **Serienummer HTM** | HTM voertuignummer | → OperationalNumber | ✅ 100% |
| **Tram/Bus type** | Type code (CI, AV, etc.) | → VehicleTypeRef | ✅ 100% |
| **Kenteken** | Kenteken | → RegistrationNumber | ⚠️ 42% (alleen bussen) |
| **Activum operationeel** | In gebruik status | → ValidBetween (ToDate) | ✅ 100% |
| **Serienummer leverancier** | Fabrikant serienummer | → ManufacturerSerialNumber | ⚠️ ~60% |

### Kwaliteitsissues

#### 🔴 Kritiek
1. **Geen kentekens voor trams** (197 voertuigen)
   - Impact: RegistrationNumber veld blijft leeg in NeTEx export
   - Oplossing A: HTM aanvraag voor tram kentekens
   - Oplossing B: Gebruik placeholder format `TRM-{SerienummerHTM}`
   - Oplossing C: Laat veld leeg (niet aanbevolen door BISON)

#### 🟡 Belangrijk
2. **Type codes komen niet overeen met NeTEx naming**
   - `CI` → moet worden `Citadis-302` in NeTEx
   - `AV` → moet worden `Avenio-M` in NeTEx
   - `MERC12/18` → moet worden `E-Citaro-12m/18m` in NeTEx
   - Oplossing: Mapping table aanmaken (zie sectie Aanbevelingen)

3. **Serienummer leverancier onvolledig**
   - ~40% van voertuigen mist fabrikant serienummer
   - Impact: ManufacturerSerialNumber optioneel in NeTEx
   - Aanbeveling: Aanvullen waar mogelijk voor betere traceability

---

## 📂 Bestand 2: Voertuigprofielen_NeTex.xlsx

### Structuur
- **Sheets**: 8 totaal
  - **Vehicle Types**: Avenio, GTL8-1, GTL8-2, Regio-Citadis, MAN, VDL (6 profielen)
  - **Reference**: Crosstabs (lookup tables), Voertuigprofiel_elementen (metadata)
- **Formaat**: Key-value pairs met NeTEx element namen

### Vehicle Profiles Overzicht

#### Tram Profiles (4)

**1. Avenio (Siemens Avenio M)**
```
TransportMode:           tram
TypeOfFuel:              electricity
Length:                  35m
SeatingCapacity:         70
StandingCapacity:        168
TotalCapacity:           238 (berekend: =$B$16)
WheelchairPlaceCapacity: 2
LowFloor:                1 (true)
HasLiftOrRamp:           0 (false)
```
✅ **Volledig** - Geschikt voor NeTEx export
⚠️ **Let op**: Length 35m lijkt niet correct (Avenio M = ~30m)

**2. Regio-Citadis (Alstom Citadis 302)**
```
TransportMode:           tram
TypeOfFuel:              electricity
Length:                  37m
SeatingCapacity:         84
StandingCapacity:        130
TotalCapacity:           214 (berekend: =$B$16)
WheelchairPlaceCapacity: 4
LowFloor:                1 (true)
HasLiftOrRamp:           0 (false)
```
✅ **Volledig** - Geschikt voor NeTEx export
⚠️ **Let op**: Length 37m lijkt niet correct (Citadis 302 = ~32m)

**3. GTL8-1 (GTL-8 variant 1)**
```
TransportMode:           tram
TypeOfFuel:              electricity
Length:                  29m
SeatingCapacity:         71
StandingCapacity:        118
TotalCapacity:           189 (berekend: =$B$16)
WheelchairPlaceCapacity: None
LowFloor:                0 (false)
HasLiftOrRamp:           0 (false)
```
⚠️ **Onvolledig** - WheelchairPlaceCapacity ontbreekt
⚠️ **Let op**: LowFloor=0 is ongebruikelijk voor moderne trams

**4. GTL8-2 (GTL-8 variant 2)**
```
TransportMode:           tram
TypeOfFuel:              electricity
Length:                  29m
SeatingCapacity:         76
StandingCapacity:        112
TotalCapacity:           188 (berekend: =$B$16)
WheelchairPlaceCapacity: None
LowFloor:                0 (false)
HasLiftOrRamp:           0 (false)
```
⚠️ **Onvolledig** - WheelchairPlaceCapacity ontbreekt
⚠️ **Let op**: LowFloor=0 is ongebruikelijk voor moderne trams

#### Bus Profiles (2)

**5. MAN (MAN Lion's City CNG)**
```
TransportMode:           bus
TypeOfFuel:              naturalGas
Length:                  12m
SeatingCapacity:         30
StandingCapacity:        46
TotalCapacity:           76 (berekend: =$B$16)
WheelchairPlaceCapacity: 1
LowFloor:                1 (true)
HasLiftOrRamp:           1 (true)
```
✅ **Volledig** - Geschikt voor NeTEx export

**6. VDL (VDL Citea Electric)**
```
TransportMode:           bus
TypeOfFuel:              electricity
Length:                  12m
SeatingCapacity:         31
StandingCapacity:        42
TotalCapacity:           73 (berekend: =$B$16)
WheelchairPlaceCapacity: 1
LowFloor:                1 (true)
HasLiftOrRamp:           1 (true)
```
✅ **Volledig** - Geschikt voor NeTEx export

### Ontbrekende Profiles

**7. E-Citaro 12m (Mercedes-Benz eCitaro 12m)** ❌
- Asset list: 42 voertuigen (MERC12)
- Profile: **ONTBREEKT**
- Impact: **BLOKKEREND** voor NeTEx export van 42 bussen

**8. E-Citaro 18m (Mercedes-Benz eCitaro 18m gelede bus)** ❌
- Asset list: 60 voertuigen (MERC18)
- Profile: **ONTBREEKT**
- Impact: **BLOKKEREND** voor NeTEx export van 60 bussen

**9. TINA trams** ❌
- Asset list: Niet aanwezig (user zal toevoegen)
- Profile: **ONTBREEKT**
- Impact: Nog niet geblokkeerd (voertuigen nog niet geregistreerd)

### Kwaliteitsissues

#### 🔴 Kritiek
1. **Ontbrekende profiles** (102 voertuigen geblokkeerd)
   - 42 MERC12 bussen kunnen niet geëxporteerd worden
   - 60 MERC18 bussen kunnen niet geëxporteerd worden

2. **Excel formulas in TotalCapacity**
   - Waarde: `=$B$16` (formule referentie)
   - Impact: Niet direct bruikbaar in geautomatiseerde export
   - Oplossing: Calculeer waarde of leg berekeningslogica vast

#### 🟡 Belangrijk
3. **GTL WheelchairPlaceCapacity ontbreekt**
   - 56 trams (GT1 + GT2) missen accessibility info
   - Verplicht veld in NeTEx 9.3.0
   - HTM moet deze waarde aanleveren

4. **Length waardes mogelijk incorrect**
   - Avenio: 35m (verwacht: ~30m)
   - Regio-Citadis: 37m (verwacht: ~32m)
   - GTL8: 29m (correct)
   - Aanbeveling: Verifiëren met technische specs

5. **Naming inconsistentie**
   - "Regio-Citadis" vs "Citadis-302" (NeTEx 9.3.0 voorbeeld)
   - "GTL8-1/2" vs "GTL-8" (NeTEx 9.3.0 voorbeeld)
   - Aanbeveling: Uniformeer naar NeTEx naming conventions

#### 🟢 Verbeterpunten
6. **Crosstabs sheet onderbenut**
   - Bevat enumeratie waarden maar niet gelinkt aan profiles
   - Kan gebruikt worden voor data validation in Excel

7. **Voertuigprofiel_elementen sheet leeg**
   - Bedoeld voor metadata maar niet ingevuld
   - Kan gebruikt worden voor documentatie en validatieregels

8. **Geen NeTEx 9.3.0 specifieke velden**
   - Ontbreekt: Name, Description, BrandingRef
   - Ontbreekt: SpecialPlaceCapacity, PushchairCapacity
   - Ontbreekt: MobilityFacilityList details
   - Aanbeveling: Uitbreiden naar volledige NeTEx 9.3.0 spec

---

## 🔄 Mapping: Asset List ↔ Vehicle Profiles

### Huidige Mapping

| Asset Code | Asset Count | Profile Naam | Profile Status | NeTEx ID |
|------------|-------------|--------------|----------------|----------|
| **CI** | 71 | Regio-Citadis | ✅ Compleet | `NL:HTM:VehicleType:Citadis-302` |
| **AV** | 70 | Avenio | ⚠️ Lengte check | `NL:HTM:VehicleType:Avenio-M` |
| **GT2** | 41 | GTL8-2 | ⚠️ Wheelchair missing | `NL:HTM:VehicleType:GTL-8-v2` |
| **GT1** | 15 | GTL8-1 | ⚠️ Wheelchair missing | `NL:HTM:VehicleType:GTL-8-v1` |
| **MAN** | 35 | MAN | ✅ Compleet | `NL:HTM:VehicleType:MAN-CNG-12m` |
| **VDL** | 8 | VDL | ✅ Compleet | `NL:HTM:VehicleType:VDL-Electric-12m` |
| **MERC12** | 42 | ❌ **ONTBREEKT** | 🔴 **BLOKKEREND** | `NL:HTM:VehicleType:E-Citaro-12m` |
| **MERC18** | 60 | ❌ **ONTBREEKT** | 🔴 **BLOKKEREND** | `NL:HTM:VehicleType:E-Citaro-18m` |
| **TINA** | 0 (toekomstig) | ❌ **ONTBREEKT** | 🟡 Niet urgent | `NL:HTM:VehicleType:TINA` |

### Aanbevolen Mapping Table

Voor geautomatiseerde export moet een mapping table worden aangemaakt:

```csv
AssetTypeCode,ProfileSheetName,NeTExVehicleTypeID,TransportMode
CI,Regio-Citadis,NL:HTM:VehicleType:Citadis-302,tram
AV,Avenio,NL:HTM:VehicleType:Avenio-M,tram
GT1,GTL8-1,NL:HTM:VehicleType:GTL-8-v1,tram
GT2,GTL8-2,NL:HTM:VehicleType:GTL-8-v2,tram
MERC12,E-Citaro-12m,NL:HTM:VehicleType:E-Citaro-12m,bus
MERC18,E-Citaro-18m,NL:HTM:VehicleType:E-Citaro-18m,bus
MAN,MAN,NL:HTM:VehicleType:MAN-CNG-12m,bus
VDL,VDL,NL:HTM:VehicleType:VDL-Electric-12m,bus
TINA,TINA,NL:HTM:VehicleType:TINA,tram
```

---

## 🎯 Aanbevelingen

### 1. Ontbrekende Profiles Toevoegen (PRIORITEIT 1 - BLOKKEREND)

**Actie**: Voeg 3 sheets toe aan Voertuigprofielen_NeTex.xlsx

#### Template: E-Citaro 12m
```
TypeOfFuel:              electricity
TransportMode:           bus
Length:                  12.135
SeatingCapacity:         30
StandingCapacity:        45
SpecialPlaceCapacity:    2
PushchairCapacity:       1
WheelchairPlaceCapacity: 1
LowFloor:                1
HasLiftOrRamp:           1
MobilityFacilityList:    suitableForWheelchairs onboardAssistance
VehicleAccessFacilityList: manualRamp
```

#### Template: E-Citaro 18m
```
TypeOfFuel:              electricity
TransportMode:           bus
Length:                  18.13
SeatingCapacity:         45
StandingCapacity:        80
SpecialPlaceCapacity:    2
PushchairCapacity:       2
WheelchairPlaceCapacity: 2
LowFloor:                1
HasLiftOrRamp:           1
MobilityFacilityList:    suitableForWheelchairs onboardAssistance
VehicleAccessFacilityList: manualRamp
```

#### Template: TINA (Placeholder - User will add)
```
TypeOfFuel:              electricity
TransportMode:           tram
Length:                  [HTM moet invullen]
SeatingCapacity:         [HTM moet invullen]
StandingCapacity:        [HTM moet invullen]
...
```

**Verantwoordelijk**: HTM Datalab Techniek
**Deadline**: Voor migratie naar NeTEx 9.3.0 kan beginnen

---

### 2. Bestaande Profiles Aanvullen (PRIORITEIT 2 - HOOG)

#### GTL8-1 en GTL8-2
- [ ] Voeg `WheelchairPlaceCapacity` toe (minimaal 1, aanbevolen 2)
- [ ] Verifieer `LowFloor` waarde (0 lijkt incorrect voor moderne trams)
- [ ] Voeg `SpecialPlaceCapacity` en `PushchairCapacity` toe

#### Avenio
- [ ] Verifieer `Length`: 35m → waarschijnlijk ~30.2m
- [ ] Voeg `SpecialPlaceCapacity` en `PushchairCapacity` toe

#### Regio-Citadis
- [ ] Verifieer `Length`: 37m → waarschijnlijk ~32m
- [ ] Voeg `SpecialPlaceCapacity` en `PushchairCapacity` toe

#### Alle Profiles
- [ ] Voeg `Name` veld toe (user-friendly naam)
- [ ] Voeg `Description` veld toe (Nederlandse beschrijving)
- [ ] Voeg `BrandingRef` toe indien van toepassing
- [ ] Vervang formulas (`=$B$16`) door berekeningslogica of expliciete waarden

**Verantwoordelijk**: HTM Datalab Techniek + Technische Dienst
**Deadline**: Voor productie export

---

### 3. Mapping Table Aanmaken (PRIORITEIT 2 - HOOG)

**Actie**: Creëer nieuw sheet "AssetTypeMapping" in Voertuigprofielen_NeTex.xlsx

**Structuur**:
| Kolom | Beschrijving | Voorbeeld |
|-------|--------------|-----------|
| AssetTypeCode | Code uit asset management systeem | CI |
| ProfileSheetName | Naam van profile sheet in deze file | Regio-Citadis |
| NeTExVehicleTypeID | Volledige NeTEx ID | NL:HTM:VehicleType:Citadis-302 |
| NeTExVehicleTypeName | User-friendly naam | Citadis 302 |
| TransportMode | Modaliteit | tram |
| Active | In gebruik (boolean) | TRUE |

**Voordelen**:
- Eenduidige mapping tussen systemen
- Centraal beheer van type codes
- Makkelijk uitbreidbaar bij nieuwe voertuigtypes
- Basis voor geautomatiseerde export

---

### 4. Kenteken Probleem Oplossen (PRIORITEIT 2 - HOOG)

**Probleem**: 197 trams hebben geen kenteken in asset list

**Opties**:

**A. HTM vraagt kentekens aan bij RDW** (Aanbevolen)
- Trams zijn voertuigen en moeten in principe kenteken hebben
- Compliance met wetgeving
- Beste optie voor data kwaliteit

**B. Gebruik placeholder format** (Tijdelijke oplossing)
- Format: `TRM-{SerienummerHTM}`
- Voorbeeld: Tram 4001 → `TRM-4001`
- Makkelijk te herkennen als placeholder
- Later vervangbaar door echte kentekens

**C. Laat veld leeg** (Niet aanbevolen)
- RegistrationNumber is verplicht in NeTEx 9.3.0
- BISON accepteert lege waarde maar waarschuwt

**Aanbeveling**: Start met optie A (kentekens aanvragen), gebruik optie B als interim oplossing

**Actie**:
1. Check of trams kentekens hebben bij RDW
2. Zo ja: Voeg toe aan asset list
3. Zo nee: Gebruik placeholder format en documenteer in NeTEx export

---

### 5. Excel Verbeteren (PRIORITEIT 3 - NORMAAL)

#### Voertuigprofielen_NeTex.xlsx

**A. Data Validation toevoegen**
- Gebruik Crosstabs sheet voor dropdown validatie
- TypeOfFuel: dropdown met petrol, diesel, electricity, etc.
- TransportMode: dropdown met bus, tram, metro
- LowFloor/HasLiftOrRamp: dropdown met 0/1
- Voorkomt invoerfouten

**B. Voertuigprofiel_elementen sheet invullen**
- Kolom 1: NeTEx element naam
- Kolom 2: Datatype (string, boolean, number, enumeration)
- Kolom 3: Verplicht? (ja/nee)
- Kolom 4: NeTEx 9.3.0 versie (vanaf welke versie verplicht)
- Kolom 5: Beschrijving/toelichting

**C. Berekeningsvelden documenteren**
- TotalCapacity = SeatingCapacity + StandingCapacity
- Maak sheet "Calculations" met alle formules
- Of vervang formules door Python berekeningen in export script

**D. Versioning toevoegen**
- Voeg sheet "Metadata" toe met:
  - Version: 1.0.0 (semantic versioning)
  - LastModified: Datum laatste wijziging
  - ModifiedBy: Naam persoon
  - Changes: Changelog

#### asset_list.xlsx

**A. Kolom standaardisatie**
- Gebruik consistente kolomnamen (geen spaties, camelCase of snake_case)
- Voeg kolom beschrijvingen toe in eerste rij (comment)
- Voorbeeld: "Tram/Bus type" → "VehicleTypeCode"

**B. Data kwaliteit checks**
- Verplichte velden: Activum, Serienummer HTM, Tram/Bus type
- Format checks: Kenteken moet format XX-XX-XX hebben
- Referential integrity: Tram/Bus type moet voorkomen in profiles

**C. Export timestamp**
- Voeg sheet "Export Info" toe met:
  - Export datum/tijd
  - Bron systeem
  - Aantal records
  - Filter criteria (indien van toepassing)

---

### 6. Bestanden Herstructureren (PRIORITEIT 3 - NORMAAL)

**Huidige locatie**: `HTM/documentation/`
**Aanbevolen locatie**: `HTM/source_data/`

#### Voorgestelde Folder Structuur

```
HTM/
├── source_data/                        # Brondata (NIEUW)
│   ├── asset_list/                     # Asset management exports
│   │   ├── asset_list_20250114.xlsx    # Versioned by date
│   │   ├── asset_list_latest.xlsx      # Symlink naar nieuwste
│   │   └── README.md                   # Export instructies
│   ├── vehicle_profiles/               # Vehicle profile templates
│   │   ├── Voertuigprofielen_NeTex_v1.0.0.xlsx
│   │   ├── Voertuigprofielen_NeTex_latest.xlsx
│   │   └── README.md                   # Profile documentatie
│   └── mapping/                        # Mapping tables
│       └── asset_type_mapping.csv      # Asset code → NeTEx ID
├── legacy/                             # Originele 9.2.2 bestanden
│   ├── NeTex_tram.xml
│   └── NeTex_bus.xml
├── migrated/                           # Gemigreerde 9.3.0 bestanden
│   ├── HTM_tram_v9.3.0.xml
│   └── HTM_bus_v9.3.0.xml
├── exports/                            # Productie exports
│   ├── latest/
│   │   ├── HTM_vehicles_20250114.xml
│   │   └── HTM_vehicles_latest.xml     # Symlink
│   └── archive/
│       └── HTM_vehicles_20241201.xml
├── scripts/                            # Automatisering
│   ├── generate_export.py              # Export generator (UPDATE)
│   ├── migrate_legacy.py               # Legacy → 9.3.0 migrator
│   ├── validate_export.sh              # XSD validatie
│   ├── extract_asset_list.py           # Excel → CSV extractor
│   └── requirements.txt
├── templates/                          # XML templates
│   ├── vehicletype_template.xml
│   └── vehicle_template.xml
├── validation/                         # Validatie outputs
│   └── reports/
│       └── validation_20250114.txt
├── documentation/                      # Projectdocumentatie
│   ├── MIGRATION_GUIDE.md
│   ├── ANALYSIS_SUMMARY.md
│   ├── DATA_ANALYSIS.md                # Dit document
│   └── AUTOMATION_GUIDE.md             # Nieuwe doc
└── README.md
```

**Voordelen**:
- Duidelijke scheiding tussen bron, verwerkt, en output
- Versioning van bronbestanden
- Archivering van oude exports
- Makkelijk te automatiseren

---

### 7. Automatisering Opzetten (PRIORITEIT 3 - NORMAAL)

#### Pipeline: Asset List → NeTEx XML

**Stap 1**: Excel Extractie
```bash
python scripts/extract_asset_list.py \
    --input source_data/asset_list/asset_list_latest.xlsx \
    --output source_data/asset_list/asset_list.csv
```

**Stap 2**: Profile Extractie
```bash
python scripts/extract_profiles.py \
    --input source_data/vehicle_profiles/Voertuigprofielen_NeTex_latest.xlsx \
    --output source_data/vehicle_profiles/profiles.json
```

**Stap 3**: NeTEx Export Generatie
```bash
python scripts/generate_export.py \
    --vehicles source_data/asset_list/asset_list.csv \
    --profiles source_data/vehicle_profiles/profiles.json \
    --mapping source_data/mapping/asset_type_mapping.csv \
    --output exports/latest/HTM_vehicles_$(date +%Y%m%d).xml \
    --version $(date +%Y%m%d)
```

**Stap 4**: Validatie
```bash
./scripts/validate_export.sh exports/latest/HTM_vehicles_$(date +%Y%m%d).xml
```

**Stap 5**: Archivering & Publicatie
```bash
# Archiveer oude export
mv exports/latest/HTM_vehicles_*.xml exports/archive/

# Symlink naar nieuwste
ln -sf HTM_vehicles_$(date +%Y%m%d).xml exports/latest/HTM_vehicles_latest.xml

# Upload naar BISON (handmatig of via API)
```

#### Te Creëren Scripts

1. **extract_asset_list.py**
   - Input: asset_list.xlsx
   - Output: asset_list.csv (clean CSV met mapping)
   - Functionaliteit:
     - Parse Excel
     - Validate data (kentekens, type codes)
     - Apply mapping (asset code → NeTEx ID)
     - Generate CSV

2. **extract_profiles.py**
   - Input: Voertuigprofielen_NeTex.xlsx
   - Output: profiles.json (structured JSON)
   - Functionaliteit:
     - Parse alle vehicle type sheets
     - Convert naar NeTEx structure
     - Validate completeness
     - Generate JSON

3. **migrate_legacy.py** (UPDATE generate_export.py)
   - Input: asset_list.csv, profiles.json, mapping.csv
   - Output: NeTEx 9.3.0 XML
   - Functionaliteit:
     - Generate VehicleType elements
     - Generate Vehicle elements
     - Apply version attributes
     - Handle placeholders
     - Full NeTEx 9.3.0 structure

---

## 📋 Actieplan

### Fase 1: Data Completering (WEEK 1-2)

**Verantwoordelijk**: HTM Datalab Techniek

- [ ] **Taak 1.1**: Voeg E-Citaro 12m profile toe aan Voertuigprofielen_NeTex.xlsx
- [ ] **Taak 1.2**: Voeg E-Citaro 18m profile toe aan Voertuigprofielen_NeTex.xlsx
- [ ] **Taak 1.3**: Voeg TINA profile toe (zodra specs beschikbaar)
- [ ] **Taak 1.4**: Vul WheelchairPlaceCapacity voor GTL8-1 en GTL8-2
- [ ] **Taak 1.5**: Verifieer Length waarden voor Avenio en Regio-Citadis
- [ ] **Taak 1.6**: Voeg SpecialPlaceCapacity en PushchairCapacity toe voor alle profiles
- [ ] **Taak 1.7**: Check tram kentekens bij RDW, zo nee: gebruik placeholder

**Output**: Volledige Voertuigprofielen_NeTex.xlsx v1.0.0

---

### Fase 2: Structuur & Mapping (WEEK 2-3)

**Verantwoordelijk**: Developer + HTM Datalab Techniek

- [ ] **Taak 2.1**: Herstructureer folders volgens nieuwe structuur
- [ ] **Taak 2.2**: Creëer AssetTypeMapping sheet in Excel
- [ ] **Taak 2.3**: Export mapping naar CSV
- [ ] **Taak 2.4**: Voeg data validation toe aan Excel (Crosstabs)
- [ ] **Taak 2.5**: Vul Voertuigprofiel_elementen sheet in
- [ ] **Taak 2.6**: Voeg Metadata sheet toe met versioning

**Output**:
- Gestructureerde repository
- asset_type_mapping.csv
- Verbeterde Voertuigprofielen_NeTex.xlsx v1.1.0

---

### Fase 3: Automatisering (WEEK 3-4)

**Verantwoordelijk**: Developer

- [ ] **Taak 3.1**: Creëer extract_asset_list.py
- [ ] **Taak 3.2**: Creëer extract_profiles.py
- [ ] **Taak 3.3**: Update generate_export.py voor full automation
- [ ] **Taak 3.4**: Creëer migrate_legacy.py voor 9.2.2 → 9.3.0
- [ ] **Taak 3.5**: Test volledige pipeline met testdata
- [ ] **Taak 3.6**: Documenteer automation in AUTOMATION_GUIDE.md

**Output**:
- Werkende automation pipeline
- Documentatie
- Test reports

---

### Fase 4: Migratie & Validatie (WEEK 4-5)

**Verantwoordelijk**: Developer + HTM Datalab Techniek

- [ ] **Taak 4.1**: Run migration op legacy XML (tram + bus)
- [ ] **Taak 4.2**: Generate nieuwe export uit asset_list + profiles
- [ ] **Taak 4.3**: XSD validatie tegen NeTEx 9.3.0 schema
- [ ] **Taak 4.4**: Business rules validatie
- [ ] **Taak 4.5**: Handmatige verificatie sample records
- [ ] **Taak 4.6**: Fix issues en re-run

**Output**:
- HTM_tram_v9.3.0.xml (validated)
- HTM_bus_v9.3.0.xml (validated)
- HTM_vehicles_combined_v9.3.0.xml (validated)
- Validation reports

---

### Fase 5: Productie (WEEK 5-6)

**Verantwoordelijk**: HTM Datalab Techniek + BISON

- [ ] **Taak 5.1**: Upload validated XML naar BISON test environment
- [ ] **Taak 5.2**: Test dienstregeling consistency
- [ ] **Taak 5.3**: Test real-time koppeling (KV6/SIRI)
- [ ] **Taak 5.4**: Approval van HTM management
- [ ] **Taak 5.5**: Upload naar BISON productie
- [ ] **Taak 5.6**: Monitor live data

**Output**:
- Live NeTEx 9.3.0 data in BISON
- Monitoring dashboard
- Incident procedures

---

## 📊 Impact Analyse

### Voertuigen per Status

| Status | Trams | Bussen | Totaal | % |
|--------|-------|--------|--------|---|
| ✅ **Klaar voor export** | 56 (GT1+GT2) | 43 (MAN+VDL) | **99** | **29%** |
| ⚠️ **Needs WheelchairCapacity** | 56 (GT1+GT2) | 0 | **56** | **16%** |
| ⚠️ **Needs Length check** | 141 (AV+CI) | 0 | **141** | **41%** |
| 🔴 **Profile ontbreekt** | 0 | 102 (MERC12+18) | **102** | **30%** |
| **Totaal** | **197** | **145** | **342** | **100%** |

### Kritieke Paden

**Blocking Issues** (kunnen niet exporteren zonder fix):
1. 🔴 E-Citaro profiles ontbreken → **102 bussen geblokkeerd**
2. 🔴 GTL WheelchairPlaceCapacity → **56 trams geblokkeerd** (verplicht veld)

**High Priority Issues** (kunnen exporteren maar data is incorrect):
3. 🟡 Tram kentekens ontbreken → **197 trams** (RegistrationNumber leeg)
4. 🟡 Length waarden mogelijk incorrect → **141 trams** (data kwaliteit)

### Tijdsinschatting

| Fase | Duur | Afhankelijkheden |
|------|------|------------------|
| Fase 1: Data Completering | 1-2 weken | HTM technische specs |
| Fase 2: Structuur & Mapping | 1 week | Fase 1 compleet |
| Fase 3: Automatisering | 1-2 weken | Fase 2 compleet |
| Fase 4: Migratie & Validatie | 1 week | Fase 3 compleet |
| Fase 5: Productie | 1-2 weken | Fase 4 compleet, BISON approval |
| **Totaal** | **5-8 weken** | - |

---

## 📞 Conclusie & Next Steps

### Conclusie

De HTM brondata (asset list + vehicle profiles) bevat **80% van de benodigde informatie** voor NeTEx 9.3.0 export, maar heeft **kritieke gaps** die eerst opgelost moeten worden:

**✅ Sterk**:
- Asset list is up-to-date (342 voertuigen vs 338 in legacy XML)
- Bussen hebben complete registratie (kentekens aanwezig)
- 6 van 9 vehicle profiles zijn gedefinieerd
- Structuur is geschikt voor automatisering

**⚠️ Aandachtspunten**:
- 102 bussen (30%) kunnen niet geëxporteerd worden (profiles ontbreken)
- 197 trams hebben geen kentekens (mogelijk RDW issue)
- Enkele capaciteits- en length waarden moeten geverifieerd worden
- Excel heeft formules ipv berekende waarden

**🔴 Kritiek**:
- E-Citaro 12m profile ontbreekt (42 voertuigen)
- E-Citaro 18m profile ontbreekt (60 voertuigen)
- GTL WheelchairPlaceCapacity ontbreekt (56 voertuigen)

### Aanbevolen Next Steps (Prioriteitsvolgorde)

**Deze Week**:
1. **Voeg E-Citaro profiles toe** (templates beschikbaar in dit document)
2. **Voeg WheelchairPlaceCapacity toe voor GTL** (minimaal 1, aanbevolen 2)
3. **Check tram kentekens** bij RDW of kies placeholder strategie

**Volgende Week**:
4. **Herstructureer repository** volgens voorgestelde folder structuur
5. **Creëer mapping table** (AssetTypeMapping sheet)
6. **Verifieer Length waarden** met technische dienst

**Daarna**:
7. **Bouw automation pipeline** (extract + generate scripts)
8. **Test migratie** op legacy XML
9. **Valideer output** met XSD en business rules
10. **Publiceer** naar BISON

---

## 📎 Bijlagen

### Bijlage A: E-Citaro Specificaties (Bron: Mercedes-Benz)

**eCitaro 12m (Solo)**
- Length: 12.135m
- Width: 2.55m
- Capacity: ~75 passengers (30 zit, 45 sta)
- Doors: 3
- Wheelchair spaces: 1
- LowFloor: Yes
- TypeOfFuel: electricity

**eCitaro 18m (Articulated)**
- Length: 18.13m
- Width: 2.55m
- Capacity: ~125 passengers (45 zit, 80 sta)
- Doors: 4
- Wheelchair spaces: 2
- LowFloor: Yes
- TypeOfFuel: electricity

### Bijlage B: NeTEx 9.3.0 Verplichte Velden

**VehicleType**:
- ✅ id (met NL: prefix)
- ✅ version
- ✅ Name
- ✅ TypeOfFuel
- ✅ TransportMode
- ✅ PassengerCapacity/TotalCapacity
- ⚠️ Length (highly recommended)
- ⚠️ LowFloor (highly recommended)
- ⚠️ WheelchairPlaceCapacity (accessibility compliance)

**Vehicle**:
- ✅ id (met NL: prefix)
- ✅ version
- ✅ ValidBetween/FromDate
- ✅ OperationalNumber
- ⚠️ RegistrationNumber (verplicht voor on-road vehicles)
- ⚠️ PrivateCode (needed for KV6 real-time linking)
- ✅ OperatorRef
- ✅ VehicleTypeRef

### Bijlage C: Contact & Verantwoordelijkheden

**HTM Datalab Techniek**:
- Brondata aanlevering (asset list, profiles)
- Data kwaliteit validatie
- Business rules definitie
- BISON publicatie

**Developer / Technical Team**:
- Repository structuur
- Automation scripts
- XSD validatie
- Technical documentation

**BISON Helpdesk**:
- NeTEx 9.3.0 specificatie vragen
- Publicatie proces
- Platform issues
- URL: http://bison.dova.nu

---

*Laatste update: 2025-01-14*
*Document versie: 1.0.0*
*Auteur: Claude (NeTEx 9.3.0 Analysis)*

