# HTM Legacy XML Analyse - Samenvatting

**Datum**: 14 januari 2025
**Analysant**: Claude (gebaseerd op NeTEx 9.3.0 specificatie)

---

## 📊 Overzicht

| Bestand | Voertuigen | VehicleTypes | Versie | Status |
|---------|------------|--------------|---------|--------|
| **NeTex_tram.xml** | 203 | 3 (GTL, Citadis, Avenio) | 9.2.2 | ⚠️ Migratie vereist |
| **NeTex_bus.xml** | 135 | 1 (placeholder) | 9.2.2 | ⚠️ Migratie vereist |
| **Totaal** | **338** | **4** | - | - |

---

## ⚠️ KRITIEKE ISSUES - Actie Vereist

### 1. 🔴 Placeholder Referenties (BLOKKEREND)

#### Tram Bestand
- **Issue**: ALLE 203 trams hebben `<OperatorRef ref="$vehicle_bus.OperatorRefRef"/>`
- **Impact**: Ongeldige referentie, XML niet bruikbaar
- **Oplossing**: Vervangen door `NL:HTM:Operator:HTM`

#### Bus Bestand
- **Issue**: ALLE 135 bussen hebben `<VehicleTypeRef ref="HTM:VehicleType:$vehicle_tram.VehicleTypeRef"/>`
- **Impact**: Onbekend bus type, classificatie onmogelijk
- **Oplossing**: HTM moet bus types aanleveren

**Status**: 🔴 **BLOKKEREND** - Kan niet migreren zonder HTM input

---

### 2. 🟡 Ontbrekende Kentekens Trams

- **Issue**: ALLE 203 trams missen `RegistrationNumber`
- **Impact**: Compliance issue, real-time koppeling moeilijker
- **Oplossing**: HTM moet kenteken lijst aanleveren

**Voorbeeld**:
```
3045 → TRM-3045 of werkelijk kenteken?
4001 → ?
5001 → ?
```

**Status**: 🟡 **HOGE PRIORITEIT** - Nodig voor volledige migratie

---

### 3. 🟢 Versie Upgrade (TECHNISCH)

- **Van**: NeTEx 9.2.2 (juni 2021)
- **Naar**: NeTEx 9.3.0 (juni 2025)
- **Wijzigingen**:
  - ✅ `version` attribuut verplicht op ALLE elementen
  - ✅ `NL:` prefix verplicht in alle IDs
  - ✅ GeneralFrame → ResourceFrame structuur
  - ✅ Vehicles in ResourceFrame ipv GeneralFrame
  - ✅ TypeOfFrame refs update

**Status**: 🟢 **KAN AUTOMATISCH** - Migratiescript beschikbaar

---

## 📋 HTM Actie Items

### Hoogste Prioriteit

1. **Bus VehicleType Mapping Aanleveren**
   ```
   Voertuig Range    → VehicleType
   =================   ====================
   1001-1500         → ? (E12m / H12m / diesel?)
   1501-2000         → ? (E18m / gelede bus?)
   2001-2008         → ? (specifieke serie?)
   ```

2. **Tram Kentekens Aanleveren**
   - CSV formaat:
     ```csv
     OperationalNumber,RegistrationNumber
     3045,??-??-??
     3050,??-??-??
     ...
     ```

### Normale Prioriteit

3. **VehicleType Specificaties Verifiëren**
   - GTL-8: TotalCapacity 208, Seating 62, Standing 146 - Klopt dit?
   - Citadis-302: TotalCapacity 210, Seating 64, Standing 146 - Klopt dit?
   - Avenio-M: TotalCapacity 198, Seating 60, Standing 138 - Klopt dit?

4. **Bus Specificaties Aanleveren**
   - Lengte (12m / 18m / anders?)
   - Brandstof (elektrisch / hybride / diesel?)
   - Capaciteiten per type

---

## 🎯 Voertuig Verdeling

### Trams (Serie 3000-5000)

| Serie | Type | Aantal | ID Range | Status |
|-------|------|--------|----------|--------|
| 3xxx | GTL-8 | 62 | 3045-3147 | ✅ Type bekend |
| 4xxx | Citadis-302 | 71 | 4001-4072 | ✅ Type bekend |
| 5xxx | Avenio-M | 70 | 5001-5070 | ✅ Type bekend |

**Totaal Trams**: 203

### Bussen (Serie 1000-2000)

| Serie | Type | Aantal | ID Range | Status |
|-------|------|--------|----------|--------|
| 1xxx | ??? | ~100 | 1001-1xxx | ❌ Type onbekend |
| 2xxx | ??? | ~35 | 2001-2008 | ❌ Type onbekend |

**Totaal Bussen**: 135

---

## 📄 Documenten Gegenereerd

### 1. MIGRATION_GUIDE.md
**Inhoud**:
- Gedetailleerde migratieacties per bestand
- Voor/na voorbeelden
- VehicleType specificaties
- Open vragen

**Locatie**: `/HTM/MIGRATION_GUIDE.md`

### 2. ANALYSIS_SUMMARY.md (dit document)
**Inhoud**:
- Executive summary
- Kritieke issues
- HTM actie items

**Locatie**: `/HTM/ANALYSIS_SUMMARY.md`

### 3. CLAUDE.MD (Hoofd documentatie)
**Inhoud**:
- Volledige NeTEx 9.3.0 specificatie
- HTM implementatie richtlijnen
- XML voorbeelden en templates

**Locatie**: `/CLAUDE.MD`

---

## 🚦 Volgende Stappen

### Stap 1: HTM Input Verzamelen ⏳
**Actie**: HTM levert aan
- [ ] Bus VehicleType mapping (CSV of lijst)
- [ ] Tram kentekens (CSV)
- [ ] Capaciteiten verificatie

**ETA**: ?

### Stap 2: Migratie Script Uitvoeren 🔧
**Actie**: Automatisch
- [ ] Python migratie script draaien
- [ ] Placeholders vervangen
- [ ] VehicleTypes toevoegen
- [ ] Version attributen toevoegen

**ETA**: 1-2 uur na ontvangst HTM data

### Stap 3: Validatie & Test ✅
**Actie**: Technisch
- [ ] XSD validatie
- [ ] Business rules check
- [ ] Sample records handmatig verifiëren

**ETA**: 2-4 uur

### Stap 4: Publicatie 🚀
**Actie**: HTM + BISON
- [ ] Upload naar BISON platform
- [ ] Dienstregeling consistentie check
- [ ] Live zetten

**ETA**: Afhankelijk van BISON proces

---

## 💡 Aanbevelingen

### Korte Termijn
1. **Verzamel ontbrekende data** (bus types, kentekens)
2. **Verifieer capaciteiten** met operationele afdeling
3. **Start migratie** zodra data compleet is

### Lange Termijn
1. **Automatiseer exports** - Script voor reguliere updates
2. **Valideer bij bron** - XSD check bij generatie
3. **Koppel met dienstregeling** - Consistentie waarborgen
4. **Monitor wijzigingen** - Alert bij VehicleType changes

---

## 📞 Support

**Vragen over deze analyse**:
- Raadpleeg MIGRATION_GUIDE.md voor details
- Raadpleeg CLAUDE.MD voor NeTEx 9.3.0 specificaties

**Technische vragen**:
- BISON helpdesk: http://bison.dova.nu
- NeTEx documentatie: `/docs/*.pdf`

**HTM Datalab Techniek**:
- Verantwoordelijk voor data aanlevering
- Contactpersoon: [In te vullen]

---

## 🔍 Status Dashboard

| Component | Status | Blocker |
|-----------|--------|---------|
| Legacy analyse | ✅ Compleet | - |
| Migratiegids | ✅ Compleet | - |
| Bus VehicleTypes | ⏳ Wacht op HTM | HTM input |
| Tram Kentekens | ⏳ Wacht op HTM | HTM input |
| Migratiescript | 🔨 In ontwikkeling | - |
| Gemigreerde XML | ❌ Nog niet | Bus types + kentekens |
| XSD Validatie | ❌ Nog niet | Gemigreerde XML |
| BISON Publicatie | ❌ Nog niet | Validatie |

**Huidige blocker**: 🔴 **HTM moet bus types en tram kentekens aanleveren**

---

*Laatste update: 2025-01-14*
*Gegenereerd door: Claude (NeTEx 9.3.0 Expert)*
