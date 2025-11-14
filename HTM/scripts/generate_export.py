#!/usr/bin/env python3
"""
HTM NeTEx Voertuigenexport Generator
Genereert NeTEx 9.3.0 compliant XML exports voor HTM voertuigen.

Gebruik:
    python generate_export.py --modaliteit tram --output ../exports/tram/export.xml
    python generate_export.py --config config.yaml --vehiclelist vehicles.csv
"""

import argparse
import csv
import yaml
from datetime import datetime
from xml.etree import ElementTree as ET
from xml.dom import minidom

# Namespace definitie
NETEX_NS = "http://www.netex.org.uk/netex"
XSI_NS = "http://www.w3.org/2001/XMLSchema-instance"

# HTM VehicleType definities
VEHICLE_TYPES = {
    'Tram-3000': {
        'description': 'HTM Tram 3000-serie',
        'fuel': 'electricity',
        'mode': 'tram',
        'length': '32.0',
        'total_capacity': 180,
        'seating': 60,
        'standing': 120,
        'special': 4,
        'pushchair': 2,
        'wheelchair': 2,
        'low_floor': 'true',
        'lift_ramp': 'false',
        'mobility': 'stepFreeAccess suitableForWheelchairs',
        'access': 'levelFloorAccess'
    },
    'Tram-4000': {
        'description': 'HTM Tram 4000-serie',
        'fuel': 'electricity',
        'mode': 'tram',
        'length': '30.0',
        'total_capacity': 165,
        'seating': 55,
        'standing': 110,
        'special': 4,
        'pushchair': 2,
        'wheelchair': 2,
        'low_floor': 'true',
        'lift_ramp': 'false',
        'mobility': 'stepFreeAccess suitableForWheelchairs',
        'access': 'levelFloorAccess'
    },
    'E12m': {
        'description': 'Elektrische standaardbus 12 meter',
        'fuel': 'electricity',
        'mode': 'bus',
        'length': '12.0',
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
    'E18m': {
        'description': 'Elektrische gelede bus 18 meter',
        'fuel': 'electricity',
        'mode': 'bus',
        'length': '18.0',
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
    'SG3-Metro': {
        'description': 'RandstadRail metro SG3',
        'fuel': 'electricity',
        'mode': 'metro',
        'length': '39.4',
        'total_capacity': 200,
        'seating': 70,
        'standing': 130,
        'special': 4,
        'pushchair': 2,
        'wheelchair': 2,
        'low_floor': 'false',
        'lift_ramp': 'false',
        'mobility': 'stepFreeAccess suitableForWheelchairs',
        'access': 'levelFloorAccess'
    }
}


def create_netex_root():
    """Creëer root PublicationDelivery element met namespaces."""
    root = ET.Element(f'{{{NETEX_NS}}}PublicationDelivery')
    root.set('version', 'ntx:1.1')
    root.set(f'{{{XSI_NS}}}schemaLocation',
             f'{NETEX_NS} ../xsd/netex-nl-geen-constraints.xsd')
    return root


def add_vehicle_type(parent, type_code, version):
    """Voeg VehicleType element toe."""
    if type_code not in VEHICLE_TYPES:
        raise ValueError(f"Onbekend voertuigtype: {type_code}")

    vtype = VEHICLE_TYPES[type_code]
    vehicle_type = ET.SubElement(parent, f'{{{NETEX_NS}}}VehicleType')
    vehicle_type.set('id', f'NL:HTM:VehicleType:{type_code}')
    vehicle_type.set('version', version)

    # Basis eigenschappen
    ET.SubElement(vehicle_type, f'{{{NETEX_NS}}}Name').text = type_code
    ET.SubElement(vehicle_type, f'{{{NETEX_NS}}}Description').text = vtype['description']
    ET.SubElement(vehicle_type, f'{{{NETEX_NS}}}TypeOfFuel').text = vtype['fuel']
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


def add_vehicle(parent, vehicle_data, version):
    """Voeg Vehicle element toe."""
    vehicle = ET.SubElement(parent, f'{{{NETEX_NS}}}Vehicle')
    vehicle.set('id', f"NL:HTM:Vehicle:{vehicle_data['operational_number']}")
    vehicle.set('version', version)
    vehicle.set('responsibilitySetRef', f"NL:HTM:ResponsibilitySet:{vehicle_data['concession']}")

    # Geldigheid
    valid_between = ET.SubElement(vehicle, f'{{{NETEX_NS}}}ValidBetween')
    ET.SubElement(valid_between, f'{{{NETEX_NS}}}FromDate').text = vehicle_data['from_date']
    if 'to_date' in vehicle_data and vehicle_data['to_date']:
        ET.SubElement(valid_between, f'{{{NETEX_NS}}}ToDate').text = vehicle_data['to_date']

    # Voertuig identificatie
    ET.SubElement(vehicle, f'{{{NETEX_NS}}}RegistrationNumber').text = vehicle_data['registration']
    ET.SubElement(vehicle, f'{{{NETEX_NS}}}OperationalNumber').text = vehicle_data['operational_number']

    private_code = ET.SubElement(vehicle, f'{{{NETEX_NS}}}PrivateCode')
    private_code.set('type', 'VehicleNumber')
    private_code.text = vehicle_data['vehicle_number']

    # Referenties
    operator_ref = ET.SubElement(vehicle, f'{{{NETEX_NS}}}OperatorRef')
    operator_ref.set('ref', 'NL:HTM:Operator:HTM')
    operator_ref.set('version', version)

    vehicle_type_ref = ET.SubElement(vehicle, f'{{{NETEX_NS}}}VehicleTypeRef')
    vehicle_type_ref.set('ref', f"NL:HTM:VehicleType:{vehicle_data['vehicle_type']}")
    vehicle_type_ref.set('version', version)

    return vehicle


def generate_export(vehicles, output_file, version=None):
    """Genereer complete NeTEx export."""
    if version is None:
        version = datetime.now().strftime('%Y%m%d')

    # Root element
    root = create_netex_root()

    # Metadata
    ET.SubElement(root, f'{{{NETEX_NS}}}PublicationTimestamp').text = \
        datetime.now().strftime('%Y-%m-%dT%H:%M:%SZ')
    ET.SubElement(root, f'{{{NETEX_NS}}}ParticipantRef').text = 'HTM'
    ET.SubElement(root, f'{{{NETEX_NS}}}Description').text = 'HTM voertuigen export'

    # Data objects
    data_objects = ET.SubElement(root, f'{{{NETEX_NS}}}dataObjects')
    composite_frame = ET.SubElement(data_objects, f'{{{NETEX_NS}}}CompositeFrame')
    composite_frame.set('id', f'NL:HTM:CompositeFrame:VehicleExport')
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
    resource_frame.set('id', 'NL:HTM:ResourceFrame:1')
    resource_frame.set('version', version)

    resource_type_ref = ET.SubElement(resource_frame, f'{{{NETEX_NS}}}TypeOfFrameRef')
    resource_type_ref.set('version', '9.3.0')
    resource_type_ref.set('ref', 'NL:BISON:TypeOfFrame:NL_VEH_RESOURCE')

    # VehicleTypes
    vehicle_types_elem = ET.SubElement(resource_frame, f'{{{NETEX_NS}}}vehicleTypes')
    used_types = set(v['vehicle_type'] for v in vehicles)
    for vtype in used_types:
        add_vehicle_type(vehicle_types_elem, vtype, version)

    # Vehicles
    vehicles_elem = ET.SubElement(resource_frame, f'{{{NETEX_NS}}}vehicles')
    for vehicle_data in vehicles:
        add_vehicle(vehicles_elem, vehicle_data, version)

    # Prettify and save
    xml_str = minidom.parseString(ET.tostring(root)).toprettyxml(indent="    ")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(xml_str)

    print(f"✅ Export gegenereerd: {output_file}")
    print(f"   - Versie: {version}")
    print(f"   - VehicleTypes: {len(used_types)}")
    print(f"   - Vehicles: {len(vehicles)}")


def load_vehicles_from_csv(csv_file):
    """Laad voertuiggegevens uit CSV bestand."""
    vehicles = []
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            vehicles.append(row)
    return vehicles


def main():
    parser = argparse.ArgumentParser(
        description='HTM NeTEx Voertuigenexport Generator'
    )
    parser.add_argument('--vehiclelist', required=True,
                        help='CSV bestand met voertuiggegevens')
    parser.add_argument('--output', required=True,
                        help='Output XML bestand')
    parser.add_argument('--version',
                        help='Versienummer (default: huidige datum YYYYMMDD)')

    args = parser.parse_args()

    # Laad voertuigen
    vehicles = load_vehicles_from_csv(args.vehiclelist)

    # Genereer export
    generate_export(vehicles, args.output, args.version)


if __name__ == '__main__':
    main()
