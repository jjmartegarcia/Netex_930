# Vehicle Profiles - Brondata

## Beschrijving
Deze folder bevat HTM voertuigprofielen (VehicleTypes) voor NeTEx export. Elk profiel definieert de technische specificaties van een voertuigtype.

## Bestanden

- **Voertuigprofielen_NeTex_latest.xlsx**: Symlink naar de meest recente versie
- **Voertuigprofielen_NeTex_vX.Y.Z.xlsx**: Versioned profiles (semantic versioning)

## Structuur Voertuigprofielen_NeTex.xlsx

### Sheets

1. **Vehicle Type Sheets** (1 per type):
   - Avenio
   - GTL8-1
   - GTL8-2
   - Regio-Citadis
   - MAN
   - VDL
   - E-Citaro-12m (TODO)
   - E-Citaro-18m (TODO)
   - TINA (TODO)

2. **Reference Sheets**:
   - **Crosstabs**: Lookup tables met geldige waarden (enumerations)
   - **Voertuigprofiel_elementen**: Metadata over NeTEx elementen
   - **AssetTypeMapping**: Mapping tussen asset codes en NeTEx IDs (TODO)

### Vehicle Type Sheet Structuur

| NeTEx Element | Kenmerk1 | Kenmerk2 | ... | Kenmerk10 |
|---------------|----------|----------|-----|-----------|
| TypeOfFuel | electricity | - | - | - |
| TransportMode | tram | - | - | - |
| Length | 32.0 | - | - | - |
| SeatingCapacity | 64 | - | - | - |
| StandingCapacity | 146 | - | - | - |
| ... | ... | ... | ... | ... |

**Kenmerk1-10**: Meerdere waarden mogelijk indien van toepassing (bijv. facilities)

## NeTEx 9.3.0 Verplichte Velden

### VehicleType
- ✅ **id**: NL:HTM:VehicleType:{TypeCode}
- ✅ **version**: YYYYMMDD
- ✅ **Name**: User-friendly naam
- ✅ **Description**: Nederlandse beschrijving
- ✅ **TypeOfFuel**: electricity, naturalGas, diesel, etc.
- ✅ **TransportMode**: tram, bus, metro
- ✅ **TotalCapacity**: Totaal aantal passagiers
- ✅ **SeatingCapacity**: Zitplaatsen
- ✅ **StandingCapacity**: Staanplaatsen
- ⚠️ **SpecialPlaceCapacity**: Speciale plaatsen (klapzitjes, etc.)
- ⚠️ **PushchairCapacity**: Kinderwagen plaatsen
- ✅ **WheelchairPlaceCapacity**: Rolstoelplaatsen (accessibility!)
- ⚠️ **Length**: Voertuiglengte in meters
- ✅ **LowFloor**: true/false (1/0 in Excel)
- ✅ **HasLiftOrRamp**: true/false (1/0 in Excel)
- ⚠️ **MobilityFacilityList**: Accessibility faciliteiten
- ⚠️ **VehicleAccessFacilityList**: Toegankelijkheidsfaciliteiten

✅ = Verplicht, ⚠️ = Sterk aanbevolen

## Ontbrekende Profiles (PRIORITEIT 1)

### 1. E-Citaro 12m
**Asset voertuigen**: 42 (MERC12)
**Template**:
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

### 2. E-Citaro 18m
**Asset voertuigen**: 60 (MERC18)
**Template**:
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

### 3. TINA
**Asset voertuigen**: 0 (toekomstig)
**Status**: Wacht op HTM specs

## Verbeterpunten Bestaande Profiles

### GTL8-1 en GTL8-2
- [ ] Voeg `WheelchairPlaceCapacity` toe (minimaal 1, aanbevolen 2)
- [ ] Verifieer `LowFloor: 0` - ongebruikelijk voor moderne trams
- [ ] Voeg `SpecialPlaceCapacity` en `PushchairCapacity` toe

### Avenio
- [ ] Verifieer `Length: 35m` (verwacht: ~30.2m volgens specs)
- [ ] Voeg `SpecialPlaceCapacity` en `PushchairCapacity` toe

### Regio-Citadis
- [ ] Verifieer `Length: 37m` (verwacht: ~32m volgens specs)
- [ ] Voeg `SpecialPlaceCapacity` en `PushchairCapacity` toe

## Gebruik in Pipeline

```bash
# Extract profiles naar JSON
python scripts/extract_profiles.py \
    --input source_data/vehicle_profiles/Voertuigprofielen_NeTex_latest.xlsx \
    --output source_data/vehicle_profiles/profiles.json

# Validate profiles
python scripts/validate_profiles.py \
    --input source_data/vehicle_profiles/profiles.json \
    --schema xsd/netex-nl-geen-constraints.xsd
```

## Versioning

Gebruik **Semantic Versioning** (X.Y.Z):
- **X (Major)**: Breaking changes (bijv. nieuwe verplichte velden)
- **Y (Minor)**: Nieuwe profiles toegevoegd
- **Z (Patch)**: Correcties in bestaande profiles

**Voorbeeld**:
- v1.0.0 → v1.1.0: E-Citaro profiles toegevoegd
- v1.1.0 → v1.1.1: Avenio length gecorrigeerd
- v1.1.1 → v2.0.0: Migratie naar NeTEx 9.4.0

## Verantwoordelijk
**HTM Datalab Techniek** + **HTM Technische Dienst** - Voertuigspecificaties en validatie

## Laatste Versie
- **Versie**: v1.0.0
- **Datum**: 2025-01-14
- **Profiles**: 6/9 compleet (67%)
- **Status**: ⚠️ 3 profiles ontbreken (E-Citaro 12m/18m, TINA)
