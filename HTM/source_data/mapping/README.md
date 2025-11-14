# Mapping Tables

## Beschrijving
Deze folder bevat mapping tables voor conversie tussen HTM interne codes en NeTEx standaard identifiers.

## Bestanden

### asset_type_mapping.csv

**Doel**: Mapping tussen Asset Management type codes en NeTEx VehicleType IDs

**Structuur**:
```csv
AssetTypeCode,ProfileSheetName,NeTExVehicleTypeID,NeTExVehicleTypeName,TransportMode,Active,Notes
CI,Regio-Citadis,NL:HTM:VehicleType:Citadis-302,Citadis 302,tram,TRUE,
...
```

**Kolommen**:
- **AssetTypeCode**: Code uit asset management systeem (CI, AV, MERC12, etc.)
- **ProfileSheetName**: Naam van sheet in Voertuigprofielen_NeTex.xlsx
- **NeTExVehicleTypeID**: Volledige NeTEx ID voor VehicleTypeRef
- **NeTExVehicleTypeName**: User-friendly naam voor rapportage
- **TransportMode**: Modaliteit (tram, bus, metro)
- **Active**: TRUE/FALSE - Is type nog in gebruik?
- **Notes**: Opmerkingen over status, issues, etc.

**Gebruik**:
```python
import pandas as pd

# Load mapping
mapping = pd.read_csv('asset_type_mapping.csv')

# Lookup NeTEx ID voor asset type
asset_code = 'CI'
netex_id = mapping[mapping['AssetTypeCode'] == asset_code]['NeTExVehicleTypeID'].iloc[0]
# Result: 'NL:HTM:VehicleType:Citadis-302'

# Filter actieve types
active_types = mapping[mapping['Active'] == 'TRUE']
```

## Toevoegen Nieuwe Types

1. Voeg rij toe aan `asset_type_mapping.csv`
2. Creëer profile sheet in `Voertuigprofielen_NeTex.xlsx`
3. Test mapping met validation script:
   ```bash
   python scripts/validate_mapping.py \
       --mapping source_data/mapping/asset_type_mapping.csv \
       --profiles source_data/vehicle_profiles/Voertuigprofielen_NeTex_latest.xlsx
   ```

## Onderhoud

### Nieuwe Voertuigtype Toevoegen
1. Verkrijg specs van HTM Technische Dienst
2. Voeg profile sheet toe aan Excel
3. Update mapping CSV
4. Run validatie
5. Commit changes met message: "feat: Add {TypeName} vehicle profile"

### Voertuigtype Deactiveren
1. Set `Active` naar `FALSE` in mapping CSV
2. Behoud profile voor historische data
3. Update documentatie
4. Commit met message: "chore: Deactivate {TypeName} vehicle type"

## Validatieregels

- [ ] Elke AssetTypeCode is uniek
- [ ] Elke ProfileSheetName komt voor in Voertuigprofielen_NeTex.xlsx
- [ ] NeTExVehicleTypeID volgt format: `NL:HTM:VehicleType:{TypeCode}`
- [ ] TransportMode is een van: tram, bus, metro, rail
- [ ] Active is TRUE of FALSE
- [ ] Actieve types hebben een compleet profile

## Verantwoordelijk
**HTM Datalab Techniek** - Mapping definitie en onderhoud

## Laatste Update
- **Datum**: 2025-01-14
- **Types**: 9 (6 actief met compleet profile, 3 actief zonder profile)
- **Status**: ⚠️ E-Citaro types missen profiles
