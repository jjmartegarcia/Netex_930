# Asset List - Brondata

## Beschrijving
Deze folder bevat exports uit het HTM Asset Management Systeem met actuele voertuiggegevens.

## Bestanden

- **asset_list_latest.xlsx**: Symlink naar de meest recente asset list
- **asset_list_YYYYMMDD.xlsx**: Gedateerde exports (versioning)

## Structuur asset_list.xlsx

| Kolom | NeTEx Mapping | Verplicht | Opmerkingen |
|-------|---------------|-----------|-------------|
| **Activum** | PrivateCode (type: AssetNumber) | ✅ | Uniek asset ID |
| **Serienummer HTM** | OperationalNumber | ✅ | HTM voertuignummer |
| **Tram/Bus type** | VehicleTypeRef (via mapping) | ✅ | Type code (CI, AV, MERC12, etc.) |
| **Kenteken** | RegistrationNumber | ⚠️ | Alleen bussen - trams missen kentekens |
| **Activum operationeel** | ValidBetween/ToDate | ✅ | Status: in/uit dienst |
| **Serienummer leverancier** | ManufacturerSerialNumber | Optioneel | ~60% compleet |
| **Locatie** | - | Nee | Voor interne HTM administratie |
| **Beschrijving** | Name (optioneel) | Nee | User-friendly naam |

## Export Instructies

1. Open Asset Management Systeem
2. Filter: Status = "Actief" OF "In gebruik"
3. Export naar Excel (.xlsx)
4. Sla op als: `asset_list_YYYYMMDD.xlsx`
5. Update symlink:
   ```bash
   cd /mnt/c/Users/martj/Repositories/Netex_930/HTM/source_data/asset_list
   ln -sf asset_list_YYYYMMDD.xlsx asset_list_latest.xlsx
   ```

## Data Kwaliteit Checks

- [ ] Alle voertuigen hebben Serienummer HTM
- [ ] Tram/Bus type komt voor in mapping table
- [ ] Bussen hebben kenteken (format: XX-XX-XX)
- [ ] Activum operationeel is ingevuld
- [ ] Geen duplicaten in Activum kolom

## Gebruik in Pipeline

```bash
# Extract naar CSV
python scripts/extract_asset_list.py \
    --input source_data/asset_list/asset_list_latest.xlsx \
    --output source_data/asset_list/asset_list.csv

# Generate NeTEx export
python scripts/generate_export.py \
    --vehicles source_data/asset_list/asset_list.csv \
    --profiles source_data/vehicle_profiles/profiles.json \
    --mapping source_data/mapping/asset_type_mapping.csv \
    --output exports/latest/HTM_vehicles_$(date +%Y%m%d).xml
```

## Verantwoordelijk
**HTM Datalab Techniek** - Asset Management data kwaliteit en export

## Laatste Export
- **Datum**: 2025-01-14
- **Voertuigen**: 342 (197 trams, 145 bussen)
- **Versie**: v1.0.0
