#!/usr/bin/env python3
"""
HTM NeTEx 9.2.2 → 9.3.0 Migratie Script

Migreert legacy NeTEx 9.2.2 XML bestanden naar NeTEx 9.3.0 formaat.
Gebruikt vehicle profiles en mapping tables voor correcte conversie.

Gebruik:
    python migrate_legacy.py --input ../legacy/NeTex_tram.xml --output ../migrated/HTM_tram_v9.3.0.xml
    python migrate_legacy.py --input ../legacy/NeTex_bus.xml --output ../migrated/HTM_bus_v9.3.0.xml
"""

import argparse
import sys
from datetime import datetime
from xml.etree import ElementTree as ET
from xml.dom import minidom
import csv

# Namespace definitie
NETEX_NS = "http://www.netex.org.uk/netex"
XSI_NS = "http://www.w3.org/2001/XMLSchema-instance"

# HTM VehicleType definities (gebaseerd op vehicle profiles + E-Citaro specs)
VEHICLE_TYPES = {
    'GTL-8': {
        'name': 'GTL-8',
        'description': 'HTM GTL-8 Gelede Tram',
        'fuel': 'electricity',
        'mode': 'tram',
        'length': '29.0',
        'total_capacity': 189,
        'seating': 71,
        'standing': 118,
        'special': 4,
        'pushchair': 2,
        'wheelchair': 2,  # PLACEHOLDER - HTM moet verifiëren
        'low_floor': 'true',  # PLACEHOLDER - Was 0 in Excel, maar moderne trams zijn lowfloor
        'lift_ramp': 'false',
        'mobility': 'lowFloor stepFreeAccess suitableForWheelchairs',
        'access': 'manualRamp'  # Required by XSD - trams gebruiken manual boarding assistance
    },
    'Citadis-302': {
        'name': 'Citadis-302',
        'description': 'Alstom Citadis 302 Tram',
        'fuel': 'electricity',
        'mode': 'tram',
        'length': '37.0',  # HTM moet verifiëren (verwacht ~32m)
        'total_capacity': 214,
        'seating': 84,
        'standing': 130,
        'special': 4,
        'pushchair': 2,
        'wheelchair': 4,
        'low_floor': 'true',
        'lift_ramp': 'false',
        'mobility': 'lowFloor stepFreeAccess suitableForWheelchairs',
        'access': 'manualRamp'  # Required by XSD - trams gebruiken manual boarding assistance
    },
    'Avenio-M': {
        'name': 'Avenio-M',
        'description': 'Siemens Avenio M Tram',
        'fuel': 'electricity',
        'mode': 'tram',
        'length': '35.0',  # HTM moet verifiëren (verwacht ~30.2m)
        'total_capacity': 238,
        'seating': 70,
        'standing': 168,
        'special': 6,
        'pushchair': 8,
        'wheelchair': 2,
        'low_floor': 'true',
        'lift_ramp': 'false',
        'mobility': 'lowFloor stepFreeAccess suitableForWheelchairs',
        'access': 'manualRamp'  # Required by XSD - trams gebruiken manual boarding assistance
    },
    'E-Citaro-12m': {
        'name': 'E-Citaro-12m',
        'description': 'Mercedes-Benz eCitaro 12m',
        'fuel': 'electricity',
        'mode': 'bus',
        'length': '12.135',
        'total_capacity': 75,
        'seating': 30,
        'standing': 45,
        'special': 2,
        'pushchair': 1,
        'wheelchair': 1,
        'low_floor': 'true',
        'lift_ramp': 'true',
        'mobility': 'suitableForWheelchairs onboardAssistance',
        'access': 'manualRamp'
    },
    'E-Citaro-18m': {
        'name': 'E-Citaro-18m',
        'description': 'Mercedes-Benz eCitaro 18m Gelede Bus',
        'fuel': 'electricity',
        'mode': 'bus',
        'length': '18.13',
        'total_capacity': 125,
        'seating': 45,
        'standing': 80,
        'special': 2,
        'pushchair': 2,
        'wheelchair': 2,
        'low_floor': 'true',
        'lift_ramp': 'true',
        'mobility': 'suitableForWheelchairs onboardAssistance',
        'access': 'manualRamp'
    },
    'MAN-CNG-12m': {
        'name': 'MAN-CNG-12m',
        'description': 'MAN Lion\'s City CNG 12m',
        'fuel': 'naturalGas',
        'mode': 'bus',
        'length': '12.0',
        'total_capacity': 76,
        'seating': 30,
        'standing': 46,
        'special': 2,
        'pushchair': 1,
        'wheelchair': 1,
        'low_floor': 'true',
        'lift_ramp': 'true',
        'mobility': 'suitableForWheelchairs onboardAssistance',
        'access': 'manualRamp'
    },
    'VDL-Electric-12m': {
        'name': 'VDL-Electric-12m',
        'description': 'VDL Citea Electric 12m',
        'fuel': 'electricity',
        'mode': 'bus',
        'length': '12.0',
        'total_capacity': 73,
        'seating': 31,
        'standing': 42,
        'special': 2,
        'pushchair': 1,
        'wheelchair': 1,
        'low_floor': 'true',
        'lift_ramp': 'true',
        'mobility': 'suitableForWheelchairs onboardAssistance',
        'access': 'manualRamp'
    }
}

# Legacy VehicleType mapping (legacy ID → NeTEx 9.3.0 ID)
LEGACY_TYPE_MAPPING = {
    'HTM:VehicleType:GTL': 'GTL-8',
    'HTM:VehicleType:Citadis': 'Citadis-302',
    'HTM:VehicleType:Avenio': 'Avenio-M',
    # Placeholder voor unknown bus types - HTM moet werkelijke mapping aanleveren
    'HTM:VehicleType:$vehicle_tram.VehicleTypeRef': 'E-Citaro-12m',  # DEFAULT - INCORRECT
}


def parse_namespace(tag):
    """Extract tag name zonder namespace."""
    return tag.split('}')[-1] if '}' in tag else tag


def add_vehicle_type(parent, type_code, version):
    """Voeg VehicleType element toe aan ResourceFrame."""
    if type_code not in VEHICLE_TYPES:
        print(f"⚠️  WARNING: Onbekend voertuigtype: {type_code}")
        return None

    vtype = VEHICLE_TYPES[type_code]
    vehicle_type = ET.SubElement(parent, f'{{{NETEX_NS}}}VehicleType')
    vehicle_type.set('id', f'NL:HTM:VehicleType:{type_code}')
    vehicle_type.set('version', version)

    # Basis eigenschappen
    ET.SubElement(vehicle_type, f'{{{NETEX_NS}}}Name').text = vtype['name']
    ET.SubElement(vehicle_type, f'{{{NETEX_NS}}}Description').text = vtype['description']
    ET.SubElement(vehicle_type, f'{{{NETEX_NS}}}FuelType').text = vtype['fuel']
    ET.SubElement(vehicle_type, f'{{{NETEX_NS}}}TransportMode').text = vtype['mode']

    # Capaciteiten
    capacities = ET.SubElement(vehicle_type, f'{{{NETEX_NS}}}capacities')
    passenger_cap = ET.SubElement(capacities, f'{{{NETEX_NS}}}PassengerCapacity')
    passenger_cap.set('id', f'NL:HTM:PassengerCapacity:{type_code}')
    passenger_cap.set('version', version)

    ET.SubElement(passenger_cap, f'{{{NETEX_NS}}}FareClass').text = 'any'
    ET.SubElement(passenger_cap, f'{{{NETEX_NS}}}TotalCapacity').text = str(vtype['total_capacity'])
    ET.SubElement(passenger_cap, f'{{{NETEX_NS}}}SeatingCapacity').text = str(vtype['seating'])
    ET.SubElement(passenger_cap, f'{{{NETEX_NS}}}StandingCapacity').text = str(vtype['standing'])
    ET.SubElement(passenger_cap, f'{{{NETEX_NS}}}SpecialPlaceCapacity').text = str(vtype['special'])
    ET.SubElement(passenger_cap, f'{{{NETEX_NS}}}PushchairCapacity').text = str(vtype['pushchair'])
    ET.SubElement(passenger_cap, f'{{{NETEX_NS}}}WheelchairPlaceCapacity').text = str(vtype['wheelchair'])

    # Toegankelijkheid
    ET.SubElement(vehicle_type, f'{{{NETEX_NS}}}LowFloor').text = vtype['low_floor']
    ET.SubElement(vehicle_type, f'{{{NETEX_NS}}}HasLiftOrRamp').text = vtype['lift_ramp']
    ET.SubElement(vehicle_type, f'{{{NETEX_NS}}}Length').text = vtype['length']

    # Faciliteiten
    facilities = ET.SubElement(vehicle_type, f'{{{NETEX_NS}}}facilities')
    facility_set = ET.SubElement(facilities, f'{{{NETEX_NS}}}ServiceFacilitySet')
    facility_set.set('id', f'NL:HTM:ServiceFacilitySet:{type_code}')
    facility_set.set('version', version)

    ET.SubElement(facility_set, f'{{{NETEX_NS}}}MobilityFacilityList').text = vtype['mobility']
    ET.SubElement(facility_set, f'{{{NETEX_NS}}}VehicleAccessFacilityList').text = vtype['access']

    return vehicle_type


def migrate_vehicle(legacy_vehicle, version, ns_map, transport_mode):
    """Converteer legacy Vehicle naar NeTEx 9.3.0 formaat."""
    # Extract legacy data
    legacy_id = legacy_vehicle.get('id', '')
    vehicle_number = legacy_id.split(':')[-1]

    # Vind OperationalNumber
    operational_elem = legacy_vehicle.find('.//{http://www.netex.org.uk/netex}OperationalNumber')
    operational_number = operational_elem.text if operational_elem is not None else vehicle_number

    # Vind legacy VehicleTypeRef
    legacy_type_ref = legacy_vehicle.find('.//{http://www.netex.org.uk/netex}VehicleTypeRef')
    legacy_type_id = legacy_type_ref.get('ref', '') if legacy_type_ref is not None else ''

    # Map naar nieuwe VehicleType
    if legacy_type_id in LEGACY_TYPE_MAPPING:
        new_type = LEGACY_TYPE_MAPPING[legacy_type_id]
    else:
        # Fallback gebaseerd op nummer ranges voor bussen
        if vehicle_number.startswith('1') or vehicle_number.startswith('2'):
            # Bus - probeer te raden op basis van nummer
            num = int(vehicle_number)
            if 1001 <= num <= 1500:
                new_type = 'E-Citaro-12m'  # PLACEHOLDER
            elif 1501 <= num <= 2000:
                new_type = 'E-Citaro-18m'  # PLACEHOLDER
            else:
                new_type = 'MAN-CNG-12m'  # PLACEHOLDER
        else:
            new_type = 'GTL-8'  # PLACEHOLDER voor unknown trams

    # Vind RegistrationNumber (alleen voor bussen)
    legacy_reg = legacy_vehicle.find('.//{http://www.netex.org.uk/netex}RegistrationNumber')
    if legacy_reg is not None and legacy_reg.text:
        registration_number = legacy_reg.text
    else:
        # Placeholder voor trams
        if transport_mode == 'tram':
            registration_number = f'TRM-{vehicle_number}'  # PLACEHOLDER
        else:
            registration_number = f'BUS-{vehicle_number}'  # PLACEHOLDER

    # Vind ResponsibilitySet - gebruik correct formaat gebaseerd op transport mode
    if transport_mode == 'tram':
        new_resp_set = 'NL:HTM:ResponsibilitySet:HGL-R'
    else:
        new_resp_set = 'NL:HTM:ResponsibilitySet:HGL-STD'

    return {
        'id': f'NL:HTM:Vehicle:{vehicle_number}',
        'version': version,
        'responsibility_set': new_resp_set,
        'operational_number': operational_number,
        'registration_number': registration_number,
        'vehicle_number': vehicle_number,
        'vehicle_type': new_type,
        'from_date': '2022-01-01T00:00:00.000Z'  # PLACEHOLDER - HTM moet werkelijke datum aanleveren
    }


def create_netex_root():
    """Creëer root PublicationDelivery element met namespaces."""
    root = ET.Element(f'{{{NETEX_NS}}}PublicationDelivery')
    root.set('version', 'ntx:1.1')
    root.set(f'{{{XSI_NS}}}schemaLocation',
             f'{NETEX_NS} ../../xsd/netex-nl-geen-constraints.xsd')
    return root


def migrate_file(input_file, output_file, version=None):
    """Migreer een legacy XML bestand naar NeTEx 9.3.0."""
    if version is None:
        version = datetime.now().strftime('%Y%m%d')

    print(f"\n🔄 Migreren: {input_file}")
    print(f"   Output: {output_file}")
    print(f"   Versie: {version}")

    # Parse legacy XML
    tree = ET.parse(input_file)
    legacy_root = tree.getroot()

    # Namespace mapping
    ns_map = {'netex': NETEX_NS}

    # Vind alle vehicles in legacy
    legacy_vehicles = legacy_root.findall('.//{http://www.netex.org.uk/netex}Vehicle')
    print(f"   Gevonden: {len(legacy_vehicles)} voertuigen")

    # Bepaal transport mode
    first_vehicle = legacy_vehicles[0] if legacy_vehicles else None
    if first_vehicle:
        type_ref = first_vehicle.find('.//{http://www.netex.org.uk/netex}VehicleTypeRef')
        type_id = type_ref.get('ref', '') if type_ref is not None else ''
        transport_mode = 'tram' if 'GTL' in type_id or 'Citadis' in type_id or 'Avenio' in type_id else 'bus'
    else:
        transport_mode = 'unknown'

    # Converteer vehicles
    vehicles = []
    used_types = set()

    for legacy_vehicle in legacy_vehicles:
        vehicle_data = migrate_vehicle(legacy_vehicle, version, ns_map, transport_mode)
        vehicles.append(vehicle_data)
        used_types.add(vehicle_data['vehicle_type'])

    print(f"   VehicleTypes: {', '.join(used_types)}")

    # Creëer nieuwe 9.3.0 structuur
    root = create_netex_root()

    # Metadata
    ET.SubElement(root, f'{{{NETEX_NS}}}PublicationTimestamp').text = \
        datetime.now().strftime('%Y-%m-%dT%H:%M:%SZ')
    ET.SubElement(root, f'{{{NETEX_NS}}}ParticipantRef').text = 'HTM'
    description = ET.SubElement(root, f'{{{NETEX_NS}}}Description')
    description.text = f'HTM {transport_mode} voertuigen export - Gemigreerd naar NeTEx 9.3.0'

    # Data objects
    data_objects = ET.SubElement(root, f'{{{NETEX_NS}}}dataObjects')
    composite_frame = ET.SubElement(data_objects, f'{{{NETEX_NS}}}CompositeFrame')
    composite_frame.set('id', f'NL:HTM:CompositeFrame:VehicleExport-{transport_mode.capitalize()}')
    composite_frame.set('version', version)

    # Type of frame
    type_ref = ET.SubElement(composite_frame, f'{{{NETEX_NS}}}TypeOfFrameRef')
    type_ref.set('ref', 'NL:BISON:TypeOfFrame:NL_VEHICLES')
    type_ref.set('version', '9.3.0')

    # Frame defaults
    frame_defaults = ET.SubElement(composite_frame, f'{{{NETEX_NS}}}FrameDefaults')
    codespace_ref = ET.SubElement(frame_defaults, f'{{{NETEX_NS}}}DefaultCodespaceRef')
    codespace_ref.set('ref', 'NL:BISON:Codespace:HTM')

    datasource_ref = ET.SubElement(frame_defaults, f'{{{NETEX_NS}}}DefaultDataSourceRef')
    datasource_ref.set('version', version)
    datasource_ref.set('ref', 'NL:HTM:DataSource:HTM')

    ET.SubElement(frame_defaults, f'{{{NETEX_NS}}}DefaultSystemOfUnits').text = 'SiMetres'

    # Frames
    frames = ET.SubElement(composite_frame, f'{{{NETEX_NS}}}frames')
    resource_frame = ET.SubElement(frames, f'{{{NETEX_NS}}}ResourceFrame')
    resource_frame.set('id', f'NL:HTM:ResourceFrame:{transport_mode.capitalize()}')
    resource_frame.set('version', version)

    resource_type_ref = ET.SubElement(resource_frame, f'{{{NETEX_NS}}}TypeOfFrameRef')
    resource_type_ref.set('version', '9.3.0')
    resource_type_ref.set('ref', 'NL:BISON:TypeOfFrame:NL_VEH_RESOURCE')

    # DataSources (moet vóór organisations komen volgens XSD)
    data_sources = ET.SubElement(resource_frame, f'{{{NETEX_NS}}}dataSources')
    data_source = ET.SubElement(data_sources, f'{{{NETEX_NS}}}DataSource')
    data_source.set('id', 'NL:HTM:DataSource:HTM')
    data_source.set('version', version)
    data_source.set('modification', 'new')
    ET.SubElement(data_source, f'{{{NETEX_NS}}}Name').text = 'HTM'
    ET.SubElement(data_source, f'{{{NETEX_NS}}}ShortName').text = 'HTM'
    ET.SubElement(data_source, f'{{{NETEX_NS}}}Email').text = 'datalab@htm.nl'

    # ResponsibilitySets (moet vóór organisations komen volgens XSD)
    # Bepaal welke concessies we nodig hebben op basis van transport mode
    resp_sets = ET.SubElement(resource_frame, f'{{{NETEX_NS}}}responsibilitySets')

    if transport_mode == 'tram':
        # Voor trams: HTM-TRAM concessie
        resp_set = ET.SubElement(resp_sets, f'{{{NETEX_NS}}}ResponsibilitySet')
        resp_set.set('id', 'NL:HTM:ResponsibilitySet:HGL-R')
        resp_set.set('version', version)
        ET.SubElement(resp_set, f'{{{NETEX_NS}}}Name').text = 'Concessie HTM Rail (HGL-R)'

        roles = ET.SubElement(resp_set, f'{{{NETEX_NS}}}roles')
        role_assignment = ET.SubElement(roles, f'{{{NETEX_NS}}}ResponsibilityRoleAssignment')
        role_assignment.set('id', 'NL:HTM:responsibilityRoleAssignment:HGL-R')
        role_assignment.set('version', version)
        ET.SubElement(role_assignment, f'{{{NETEX_NS}}}StakeholderRoleType').text = 'entityLegalOwnership'

        resp_area_ref = ET.SubElement(role_assignment, f'{{{NETEX_NS}}}ResponsibleAreaRef')
        resp_area_ref.set('nameOfRefClass', 'TransportAdministrativeZone')
        resp_area_ref.set('version', 'any')
        resp_area_ref.set('ref', 'NL:DOVA:TransportAdministrativeZone:HGL-R')
    else:
        # Voor bussen: HTM-STD concessie
        resp_set = ET.SubElement(resp_sets, f'{{{NETEX_NS}}}ResponsibilitySet')
        resp_set.set('id', 'NL:HTM:ResponsibilitySet:HGL-STD')
        resp_set.set('version', version)
        ET.SubElement(resp_set, f'{{{NETEX_NS}}}Name').text = 'Concessie HTM Stadsvervoer (HGL-STD)'

        roles = ET.SubElement(resp_set, f'{{{NETEX_NS}}}roles')
        role_assignment = ET.SubElement(roles, f'{{{NETEX_NS}}}ResponsibilityRoleAssignment')
        role_assignment.set('id', 'NL:HTM:responsibilityRoleAssignment:HGL-STD')
        role_assignment.set('version', version)
        ET.SubElement(role_assignment, f'{{{NETEX_NS}}}StakeholderRoleType').text = 'entityLegalOwnership'

        resp_area_ref = ET.SubElement(role_assignment, f'{{{NETEX_NS}}}ResponsibleAreaRef')
        resp_area_ref.set('nameOfRefClass', 'TransportAdministrativeZone')
        resp_area_ref.set('version', 'any')
        resp_area_ref.set('ref', 'NL:DOVA:TransportAdministrativeZone:HGL-STD')

    # Operator
    organisations = ET.SubElement(resource_frame, f'{{{NETEX_NS}}}organisations')
    operator = ET.SubElement(organisations, f'{{{NETEX_NS}}}Operator')
    operator.set('id', 'NL:HTM:Operator:HTM')
    operator.set('version', version)
    ET.SubElement(operator, f'{{{NETEX_NS}}}Name').text = 'HTM Personenvervoer NV'
    ET.SubElement(operator, f'{{{NETEX_NS}}}ShortName').text = 'HTM'

    # VehicleTypes
    vehicle_types_elem = ET.SubElement(resource_frame, f'{{{NETEX_NS}}}vehicleTypes')
    for vtype in sorted(used_types):
        add_vehicle_type(vehicle_types_elem, vtype, version)

    # Vehicles
    vehicles_elem = ET.SubElement(resource_frame, f'{{{NETEX_NS}}}vehicles')
    for vehicle_data in vehicles:
        vehicle = ET.SubElement(vehicles_elem, f'{{{NETEX_NS}}}Vehicle')
        vehicle.set('id', vehicle_data['id'])
        vehicle.set('version', vehicle_data['version'])
        vehicle.set('responsibilitySetRef', vehicle_data['responsibility_set'])

        # Geldigheid
        valid_between = ET.SubElement(vehicle, f'{{{NETEX_NS}}}ValidBetween')
        ET.SubElement(valid_between, f'{{{NETEX_NS}}}FromDate').text = vehicle_data['from_date']

        # Identificatie (volgorde volgens NeTEx core schema)
        ET.SubElement(vehicle, f'{{{NETEX_NS}}}RegistrationNumber').text = vehicle_data['registration_number']
        ET.SubElement(vehicle, f'{{{NETEX_NS}}}OperationalNumber').text = vehicle_data['operational_number']

        # Referenties komen voor PrivateCode volgens XSD ordering
        operator_ref = ET.SubElement(vehicle, f'{{{NETEX_NS}}}OperatorRef')
        operator_ref.set('ref', 'NL:HTM:Operator:HTM')
        operator_ref.set('version', version)

        vehicle_type_ref = ET.SubElement(vehicle, f'{{{NETEX_NS}}}VehicleTypeRef')
        vehicle_type_ref.set('ref', f"NL:HTM:VehicleType:{vehicle_data['vehicle_type']}")
        vehicle_type_ref.set('version', version)

        # PrivateCode komt NA referenties (optioneel NL extension)
        # NOTE: PrivateCode may not validate against strict XSD - verifieer met BISON
        private_code = ET.SubElement(vehicle, f'{{{NETEX_NS}}}PrivateCode')
        private_code.set('type', 'VehicleNumber')
        private_code.text = vehicle_data['vehicle_number']

    # Prettify and save
    xml_str = minidom.parseString(ET.tostring(root, encoding='utf-8')).toprettyxml(indent="    ")

    # Remove empty lines
    xml_lines = [line for line in xml_str.split('\n') if line.strip()]
    xml_str = '\n'.join(xml_lines)

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(xml_str)

    print(f"✅ Migratie compleet!")
    print(f"   - VehicleTypes: {len(used_types)}")
    print(f"   - Vehicles: {len(vehicles)}")
    print(f"   - Output: {output_file}")

    # Warnings
    print(f"\n⚠️  PLACEHOLDERS GEBRUIKT:")
    if transport_mode == 'tram':
        print(f"   - RegistrationNumber: TRM-{{nummer}} (HTM moet kentekens aanleveren)")
        print(f"   - WheelchairPlaceCapacity: 2 (HTM moet verifiëren voor GTL)")
        print(f"   - LowFloor: true voor GTL (was false in Excel - HTM moet verifiëren)")
    print(f"   - ValidBetween/FromDate: 2022-01-01 (HTM moet werkelijke data aanleveren)")
    if 'E-Citaro' in ' '.join(used_types):
        print(f"   - E-Citaro VehicleTypes: Gebaseerd op specs, HTM moet verifiëren")

    return {
        'vehicle_count': len(vehicles),
        'vehicle_types': list(used_types),
        'transport_mode': transport_mode
    }


def main():
    parser = argparse.ArgumentParser(
        description='HTM NeTEx 9.2.2 → 9.3.0 Migratie Tool'
    )
    parser.add_argument('--input', required=True,
                        help='Legacy NeTEx XML bestand (9.2.2)')
    parser.add_argument('--output', required=True,
                        help='Output NeTEx XML bestand (9.3.0)')
    parser.add_argument('--version',
                        help='Versienummer (default: huidige datum YYYYMMDD)')

    args = parser.parse_args()

    try:
        result = migrate_file(args.input, args.output, args.version)
        print(f"\n🎉 Migratie succesvol afgerond!")
        return 0
    except Exception as e:
        print(f"\n❌ ERROR: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
