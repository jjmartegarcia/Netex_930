# HTM Voertuigenexport - Implementatie Folder

Deze folder bevat HTM-specifieke implementaties en hulpmiddelen voor het genereren van NeTEx voertuigenexports.

## 🚨 STATUS: Migratie van 9.2.2 → 9.3.0 in Progress

**Brondata geanalyseerd**: ✅ Compleet
- **Legacy XML**: 338 voertuigen (203 trams, 135 bussen) - data van 2022-05-18
- **Asset List**: 342 voertuigen (197 trams, 145 bussen) - actuele data 2025-01-14
- **Vehicle Profiles**: 6 van 9 profielen compleet (67%)

**Kritieke issues geïdentificeerd**: ⚠️
1. 🔴 **E-Citaro profiles ontbreken** (102 bussen geblokkeerd)
2. 🔴 **GTL WheelchairPlaceCapacity ontbreekt** (56 trams geblokkeerd)
3. 🟡 **Tram kentekens ontbreken** (197 trams)
4. 🟡 **Length waarden verificatie nodig** (Avenio, Citadis)

**📋 Zie documentation/DATA_ANALYSIS.md voor volledige analyse, aanbevelingen en actieplan**

---

## 📂 Folder Structuur

```
HTM/
├── source_data/                     # 📦 Brondata (NIEUW)
│   ├── asset_list/                  # Asset management exports
│   │   ├── asset_list_latest.xlsx   # → Symlink naar nieuwste
│   │   ├── asset_list_20250114.xlsx # Versioned export
│   │   └── README.md
│   ├── vehicle_profiles/            # Vehicle profiel templates
│   │   ├── Voertuigprofielen_NeTex_latest.xlsx
│   │   ├── Voertuigprofielen_NeTex_v1.0.0.xlsx
│   │   └── README.md
│   └── mapping/                     # Mapping tables
│       ├── asset_type_mapping.csv   # Asset code → NeTEx ID
│       └── README.md
├── legacy/                          # ⚠️ Originele 9.2.2 bestanden
│   ├── NeTex_tram.xml              # 203 tram voertuigen (NIET GEBRUIKEN)
│   └── NeTex_bus.xml               # 135 bus voertuigen (NIET GEBRUIKEN)
├── migrated/                        # ✅ Gemigreerde 9.3.0 bestanden (TODO)
│   ├── HTM_tram_v9.3.0.xml
│   └── HTM_bus_v9.3.0.xml
├── exports/                         # Productie exports
│   ├── latest/
│   │   └── HTM_vehicles_latest.xml
│   └── archive/
├── templates/                       # XML templates
│   ├── vehicletype_template.xml
│   └── vehicle_template.xml
├── scripts/                         # Automatisering
│   ├── generate_export.py          # Export generator
│   ├── extract_asset_list.py       # Excel → CSV extractor (TODO)
│   ├── extract_profiles.py         # Profiles → JSON (TODO)
│   ├── migrate_legacy.py           # 9.2.2 → 9.3.0 migrator (TODO)
│   └── validate_export.sh          # XSD validatie
├── validation/                      # Validatie outputs
│   └── reports/
├── documentation/                   # Projectdocumentatie
│   ├── DATA_ANALYSIS.md            # 📊 Brondata analyse & aanbevelingen
│   ├── MIGRATION_GUIDE.md          # 📖 Gedetailleerde migratiegids
│   └── ANALYSIS_SUMMARY.md         # 📊 Analyse samenvatting
└── README.md                        # Dit bestand
```

## 🚀 Quick Start

### 1. Update Brondata
```bash
# Export asset list uit Asset Management Systeem
# Sla op als: HTM/source_data/asset_list/asset_list_YYYYMMDD.xlsx
# Update symlink naar nieuwste versie
cd HTM/source_data/asset_list
ln -sf asset_list_YYYYMMDD.xlsx asset_list_latest.xlsx

# Update vehicle profiles indien nodig
cd HTM/source_data/vehicle_profiles
# Bewerk Voertuigprofielen_NeTex_vX.Y.Z.xlsx
# Update symlink
ln -sf Voertuigprofielen_NeTex_vX.Y.Z.xlsx Voertuigprofielen_NeTex_latest.xlsx
```

### 2. Genereer Export (Geautomatiseerd - TODO)
```bash
cd HTM/scripts

# Stap 1: Extract brondata
python extract_asset_list.py \
    --input ../source_data/asset_list/asset_list_latest.xlsx \
    --output ../source_data/asset_list/asset_list.csv

python extract_profiles.py \
    --input ../source_data/vehicle_profiles/Voertuigprofielen_NeTex_latest.xlsx \
    --output ../source_data/vehicle_profiles/profiles.json

# Stap 2: Generate NeTEx XML
python generate_export.py \
    --vehicles ../source_data/asset_list/asset_list.csv \
    --profiles ../source_data/vehicle_profiles/profiles.json \
    --mapping ../source_data/mapping/asset_type_mapping.csv \
    --output ../exports/latest/HTM_vehicles_$(date +%Y%m%d).xml \
    --version $(date +%Y%m%d)
```

### 3. Valideer Export
```bash
cd HTM/scripts
./validate_export.sh ../exports/latest/HTM_vehicles_$(date +%Y%m%d).xml
```

### 4. Publiceer naar BISON
Upload het gevalideerde bestand naar het BISON portaal.

## 📋 VehicleTypes per Modaliteit

### Tram (197 voertuigen)
- **Citadis-302** (CI): Alstom Citadis 302 (71 voertuigen) - ⚠️ Verify length
- **Avenio-M** (AV): Siemens Avenio M (70 voertuigen) - ⚠️ Verify length
- **GTL-8-v2** (GT2): GTL-8 variant 2 (41 voertuigen) - ⚠️ Needs WheelchairCapacity
- **GTL-8-v1** (GT1): GTL-8 variant 1 (15 voertuigen) - ⚠️ Needs WheelchairCapacity
- **TINA**: TINA tram (0 voertuigen) - ❌ Profile ontbreekt

### Bus (145 voertuigen)
- **E-Citaro-18m** (MERC18): Mercedes eCitaro 18m (60 voertuigen) - ❌ **Profile ontbreekt**
- **E-Citaro-12m** (MERC12): Mercedes eCitaro 12m (42 voertuigen) - ❌ **Profile ontbreekt**
- **MAN-CNG-12m** (MAN): MAN Lion's City CNG (35 voertuigen) - ✅ Compleet
- **VDL-Electric-12m** (VDL): VDL Citea Electric (8 voertuigen) - ✅ Compleet

**Status**: 6/9 profiles compleet (67%) - 3 profiles moeten worden toegevoegd

## 🔧 Configuratie

### Brondata Locaties
- **Asset List**: `source_data/asset_list/asset_list_latest.xlsx`
- **Vehicle Profiles**: `source_data/vehicle_profiles/Voertuigprofielen_NeTex_latest.xlsx`
- **Mapping**: `source_data/mapping/asset_type_mapping.csv`

### Pipeline Configuratie (TODO)
Pas configuratie aan in `scripts/config.yaml`:
- Operator gegevens (NL:HTM:Operator:HTM)
- Concessie referenties (ResponsibilitySet)
- Default waarden (ValidBetween, etc.)
- Output format opties

## 📊 Data Kwaliteit

### Volledigheid
- ✅ **Asset List**: 342 voertuigen (100%)
- ⚠️ **Kentekens**: 145 bussen (100%), 0 trams (0%)
- ⚠️ **Vehicle Profiles**: 6 van 9 compleet (67%)

### Prioriteit Issues
1. 🔴 **BLOKKEREND**: E-Citaro 12m/18m profiles toevoegen (102 bussen)
2. 🔴 **BLOKKEREND**: GTL WheelchairPlaceCapacity toevoegen (56 trams)
3. 🟡 **HOOG**: Tram kentekens verkrijgen of placeholder strategie kiezen
4. 🟡 **NORMAAL**: Length waarden verifiëren (Avenio, Citadis)

**Zie documentation/DATA_ANALYSIS.md voor gedetailleerd actieplan**

## 📞 Contact

**Team**: HTM Datalab Techniek
**Verantwoordelijkheid**: Voertuigdata levering volgens NeTEx 9.3.0 standaard
