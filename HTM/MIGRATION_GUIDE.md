# HTM NeTEx 9.2.2 → 9.3.0 Migratie Guide

## 📊 Analyse Legacy Bestanden

### Bestanden
- **NeTex_tram.xml**: 203 tram voertuigen (versie 2022-05-18)
- **NeTex_bus.xml**: 135 bus voertuigen (versie 2022-05-18)

### Huidige Versie
**NeTEx 9.2.2** → **NeTEx 9.3.0**

## 🔴 Kritieke Issues

### 1. Placeholder Referenties

#### Tram Bestand (203 occurrences)
```xml
<!-- FOUT in legacy -->
<OperatorRef ref="$vehicle_bus.OperatorRefRef"/>

<!-- CORRECT in 9.3.0 -->
<OperatorRef ref="NL:HTM:Operator:HTM" version="20250114"/>
```

#### Bus Bestand (135 occurrences)
```xml
<!-- FOUT in legacy -->
<VehicleTypeRef ref="HTM:VehicleType:$vehicle_tram.VehicleTypeRef"/>

<!-- CORRECT in 9.3.0 - voorbeeld -->
<VehicleTypeRef ref="NL:HTM:VehicleType:E12m" version="20250114"/>
```

### 2. Ontbrekende Velden

| Veld | Tram | Bus | Oplossing |
|------|------|-----|-----------|
| **RegistrationNumber** | ❌ ALLE 203 | ✅ Aanwezig | Moet toegevoegd worden voor trams |
| **PrivateCode** | ❌ ALLE 203 | ❌ ALLE 135 | Voeg toe voor KV6 koppeling |
| **version attribuut** | ❌ | ❌ | Verplicht in 9.3.0 |

### 3. Frame Structuur Wijziging

#### Legacy 9.2.2
```xml
<CompositeFrame version="2022-05-18" id="HTM:CompositeFrame:Rail">
  <frames>
    <GeneralFrame id="HTM:GeneralFrame:VoertuigenRail">
      <TypeOfFrameRef ref="BISON:TypeOfFrame:NL_VEH_DATA" version="9.2.2"/>
      <members>
        <Vehicle id="HTM:Vehicle:3045">...</Vehicle>
      </members>
    </GeneralFrame>
    <GeneralFrame id="HTM:GeneralFrame:StamgegevensRail">
      <TypeOfFrameRef ref="BISON:TypeOfFrame:NL_VEH_METADATA" version="9.2.2"/>
      <members>
        <DataSource>...</DataSource>
        <ResponsibilitySet>...</ResponsibilitySet>
      </members>
    </GeneralFrame>
  </frames>
</CompositeFrame>
```

#### NeTEx 9.3.0
```xml
<CompositeFrame version="20250114" id="NL:HTM:CompositeFrame:VehicleExport">
  <TypeOfFrameRef ref="NL:BISON:TypeOfFrame:NL_VEHICLES" version="9.3.0"/>
  <frames>
    <ResourceFrame id="NL:HTM:ResourceFrame:1" version="20250114">
      <TypeOfFrameRef ref="NL:BISON:TypeOfFrame:NL_VEH_RESOURCE" version="9.3.0"/>
      <dataSources>
        <DataSource id="NL:HTM:DataSource:HTM" version="20250114">...</DataSource>
      </dataSources>
      <responsibilitySets>
        <ResponsibilitySet id="NL:HTM:ResponsibilitySet:HGL-R" version="20250114">...</ResponsibilitySet>
      </responsibilitySets>
      <organisations>
        <Operator id="NL:HTM:Operator:HTM" version="20250114">...</Operator>
      </organisations>
      <vehicleTypes>
        <VehicleType id="NL:HTM:VehicleType:GTL" version="20250114">...</VehicleType>
      </vehicleTypes>
      <vehicles>
        <Vehicle id="NL:HTM:Vehicle:3045" version="20250114">...</Vehicle>
      </vehicles>
    </ResourceFrame>
  </frames>
</CompositeFrame>
```

### 4. ID Prefix Wijziging

**Legacy**: `HTM:` prefix
**9.3.0**: `NL:HTM:` prefix (verplicht voor EU compatibiliteit)

| Legacy ID | NeTEx 9.3.0 ID |
|-----------|----------------|
| `HTM:Vehicle:3045` | `NL:HTM:Vehicle:3045` |
| `HTM:VehicleType:GTL` | `NL:HTM:VehicleType:GTL` |
| `HTM:Operator:HTM` | `NL:HTM:Operator:HTM` |
| `BISON:TypeOfFrame:NL_VEHICLES` | `NL:BISON:TypeOfFrame:NL_VEHICLES` |

## 🔧 Migratieacties

### Acties per Bestand

#### NeTex_tram.xml → NeTex_tram_v9.3.0.xml

1. **Version attributen toevoegen** aan ALLE elementen
2. **ID prefixes**: `HTM:` → `NL:HTM:`
3. **OperatorRef placeholder** vervangen:
   - Van: `$vehicle_bus.OperatorRefRef`
   - Naar: `NL:HTM:Operator:HTM`
4. **RegistrationNumbers genereren** voor 203 trams
   - Format: `TRM-{OperationalNumber}` (placeholder)
   - Of lege waarde met opmerking
5. **PrivateCode toevoegen** (= OperationalNumber)
6. **Frame restructureren**: GeneralFrame → ResourceFrame
7. **TypeOfFrame refs updaten** naar 9.3.0
8. **VehicleType definities toevoegen** voor GTL, Citadis, Avenio

#### NeTex_bus.xml → NeTex_bus_v9.3.0.xml

1. **Version attributen toevoegen** aan ALLE elementen
2. **ID prefixes**: `HTM:` → `NL:HTM:`
3. **VehicleTypeRef placeholder** vervangen:
   - Van: `HTM:VehicleType:$vehicle_tram.VehicleTypeRef`
   - Naar: Werkelijke bus types (E12m, E18m, etc.)
4. **PrivateCode toevoegen** (= OperationalNumber)
5. **Frame restructureren**: GeneralFrame → ResourceFrame
6. **TypeOfFrame refs updaten** naar 9.3.0
7. **VehicleType definities toevoegen** voor bus types

## 📋 Voertuigtype Mapping

### Tram Types (Legacy → 9.3.0)

| Legacy Type | Aantal | 9.3.0 Type | Beschrijving |
|-------------|--------|------------|--------------|
| `HTM:VehicleType:GTL` | 62 | `NL:HTM:VehicleType:GTL-8` | GTL-8 Gelede Tram (3xxx serie) |
| `HTM:VehicleType:Citadis` | 71 | `NL:HTM:VehicleType:Citadis-302` | Alstom Citadis 302 (4xxx serie) |
| `HTM:VehicleType:Avenio` | 70 | `NL:HTM:VehicleType:Avenio-M` | Siemens Avenio M (5xxx serie) |

### Bus Types (Nieuw - placeholders oplossen)

Gebaseerd op HTM vloot:
- **1001-1500**: `NL:HTM:VehicleType:E12m` - Elektrische 12m bus
- **1501-2000**: `NL:HTM:VehicleType:E18m` - Elektrische 18m gelede bus
- **2001-2500**: `NL:HTM:VehicleType:H12m` - Hybride 12m bus

**Actie vereist**: HTM moet werkelijke bus types aanleveren!

## 🎯 VehicleType Specificaties (Te Creëren)

### GTL-8 (GTL Gelede Tram)
```xml
<VehicleType id="NL:HTM:VehicleType:GTL-8" version="20250114">
    <Name>GTL-8</Name>
    <Description>HTM GTL-8 Gelede Tram</Description>
    <TypeOfFuel>electricity</TypeOfFuel>
    <TransportMode>tram</TransportMode>
    <capacities>
        <PassengerCapacity id="NL:HTM:PassengerCapacity:GTL-8" version="20250114">
            <FareClass>any</FareClass>
            <TotalCapacity>208</TotalCapacity>
            <SeatingCapacity>62</SeatingCapacity>
            <StandingCapacity>146</StandingCapacity>
            <WheelchairPlaceCapacity>2</WheelchairPlaceCapacity>
        </PassengerCapacity>
    </capacities>
    <LowFloor>true</LowFloor>
    <HasLiftOrRamp>false</HasLiftOrRamp>
    <Length>28.8</Length>
    <facilities>
        <ServiceFacilitySet id="NL:HTM:ServiceFacilitySet:GTL-8" version="20250114">
            <MobilityFacilityList>stepFreeAccess suitableForWheelchairs</MobilityFacilityList>
            <VehicleAccessFacilityList>levelFloorAccess</VehicleAccessFacilityList>
        </ServiceFacilitySet>
    </facilities>
</VehicleType>
```

### Citadis-302
```xml
<VehicleType id="NL:HTM:VehicleType:Citadis-302" version="20250114">
    <Name>Citadis-302</Name>
    <Description>Alstom Citadis 302 Tram</Description>
    <TypeOfFuel>electricity</TypeOfFuel>
    <TransportMode>tram</TransportMode>
    <capacities>
        <PassengerCapacity id="NL:HTM:PassengerCapacity:Citadis-302" version="20250114">
            <FareClass>any</FareClass>
            <TotalCapacity>210</TotalCapacity>
            <SeatingCapacity>64</SeatingCapacity>
            <StandingCapacity>146</StandingCapacity>
            <WheelchairPlaceCapacity>2</WheelchairPlaceCapacity>
        </PassengerCapacity>
    </capacities>
    <LowFloor>true</LowFloor>
    <HasLiftOrRamp>false</HasLiftOrRamp>
    <Length>32.0</Length>
    <facilities>
        <ServiceFacilitySet id="NL:HTM:ServiceFacilitySet:Citadis-302" version="20250114">
            <MobilityFacilityList>stepFreeAccess suitableForWheelchairs</MobilityFacilityList>
            <VehicleAccessFacilityList>levelFloorAccess</VehicleAccessFacilityList>
        </ServiceFacilitySet>
    </facilities>
</VehicleType>
```

### Avenio-M
```xml
<VehicleType id="NL:HTM:VehicleType:Avenio-M" version="20250114">
    <Name>Avenio-M</Name>
    <Description>Siemens Avenio M Tram</Description>
    <TypeOfFuel>electricity</TypeOfFuel>
    <TransportMode>tram</TransportMode>
    <capacities>
        <PassengerCapacity id="NL:HTM:PassengerCapacity:Avenio-M" version="20250114">
            <FareClass>any</FareClass>
            <TotalCapacity>198</TotalCapacity>
            <SeatingCapacity>60</SeatingCapacity>
            <StandingCapacity>138</StandingCapacity>
            <WheelchairPlaceCapacity>2</WheelchairPlaceCapacity>
        </PassengerCapacity>
    </capacities>
    <LowFloor>true</LowFloor>
    <HasLiftOrRamp>false</HasLiftOrRamp>
    <Length>30.2</Length>
    <facilities>
        <ServiceFacilitySet id="NL:HTM:ServiceFacilitySet:Avenio-M" version="20250114">
            <MobilityFacilityList>stepFreeAccess suitableForWheelchairs</MobilityFacilityList>
            <VehicleAccessFacilityList>levelFloorAccess</VehicleAccessFacilityList>
        </ServiceFacilitySet>
    </facilities>
</VehicleType>
```

## ⚠️ Open Vragen voor HTM

### 1. RegistrationNumbers voor Trams
**Vraag**: Wat zijn de kentekens van de tram voertuigen 3045-5070?

**Opties**:
- A) HTM levert kenteken lijst aan
- B) Gebruik placeholder format: `TRM-{nummer}` (bijv. TRM-3045)
- C) Laat veld leeg (niet aanbevolen)

### 2. Bus VehicleTypes
**Vraag**: Welke bus types heeft HTM in gebruik voor voertuigen 1001-2008?

**Actie vereist**: HTM moet aangeven:
- Welke voertuignummers bij welk type horen
- Type specificaties (lengte, capaciteit, brandstof)

**Geschatte verdeling** (te verifiëren):
- 1001-1500: 12m elektrische bussen
- 1501-2000: 18m gelede elektrische bussen
- 2001-2008: 12m hybride bussen

### 3. Capaciteiten Verificatie
**Vraag**: Zijn de capaciteiten in VehicleType definities correct?

**Actie**: HTM moet specificaties verifiëren voor:
- TotalCapacity
- SeatingCapacity
- StandingCapacity
- WheelchairPlaceCapacity

## 📝 Migratie Checklist

- [ ] Legacy bestanden geanalyseerd
- [ ] VehicleType definities gecreëerd voor GTL, Citadis, Avenio
- [ ] Bus VehicleType mapping bepaald (wacht op HTM input)
- [ ] RegistrationNumbers voor trams toegevoegd (wacht op HTM input)
- [ ] PrivateCode velden toegevoegd (= OperationalNumber)
- [ ] Alle ID prefixes geupdate naar NL:HTM:
- [ ] Version attributen toegevoegd aan alle elementen
- [ ] Frame structuur gemigreerd naar ResourceFrame
- [ ] TypeOfFrame refs geupdate naar 9.3.0
- [ ] Placeholders vervangen
- [ ] Extensions/TransportMode verplaatst naar VehicleType
- [ ] Operator element toegevoegd aan ResourceFrame
- [ ] XSD validatie uitgevoerd
- [ ] Gemigreerde bestanden opgeslagen in HTM/migrated/

## 🚀 Volgende Stappen

1. **HTM Input Verzamelen**:
   - Kentekens trams
   - Bus type mapping
   - Capaciteiten verificatie

2. **Automatische Migratie**:
   - Python script uitvoeren voor bulk conversie
   - Placeholders vervangen
   - VehicleTypes toevoegen

3. **Validatie**:
   - XSD validatie tegen netex-nl-geen-constraints.xsd
   - Business rules check
   - Consistentie check met dienstregeling

4. **Publicatie**:
   - Upload naar BISON platform
   - Documentatie bijwerken

---

*Gegenereerd: 2025-01-14*
*Bron bestanden: HTM/legacy/NeTex_tram.xml, HTM/legacy/NeTex_bus.xml*
