#!/usr/bin/env python3
"""
NeTEx XML Validatie Script

Valideert NeTEx XML bestanden tegen het NeTEx XSD schema.

Gebruik:
    python validate_xml.py ../migrated/HTM_tram_v9.3.0.xml
    python validate_xml.py ../migrated/HTM_bus_v9.3.0.xml
"""

import argparse
import sys
from lxml import etree

def validate_xml(xml_file, xsd_file):
    """Valideer XML bestand tegen XSD schema."""
    print(f"\n🔍 Valideren: {xml_file}")
    print(f"   Schema: {xsd_file}")

    try:
        # Parse XSD schema
        with open(xsd_file, 'rb') as f:
            schema_root = etree.XML(f.read())
        schema = etree.XMLSchema(schema_root)

        # Parse XML bestand
        with open(xml_file, 'rb') as f:
            doc = etree.parse(f)

        # Valideer
        if schema.validate(doc):
            print(f"✅ GELDIG: XML bestand is geldig volgens NeTEx schema")
            return True
        else:
            print(f"❌ ONGELDIG: XML bestand bevat validatiefouten:")
            for error in schema.error_log:
                print(f"   Regel {error.line}: {error.message}")
            return False

    except etree.XMLSyntaxError as e:
        print(f"❌ SYNTAX FOUT: {e}")
        return False
    except Exception as e:
        print(f"❌ FOUT: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    parser = argparse.ArgumentParser(
        description='NeTEx XML Validatie Tool'
    )
    parser.add_argument('xml_file',
                        help='XML bestand om te valideren')
    parser.add_argument('--schema',
                        default='../../NeTEx-NL-9.3.0/xsd/netex-nl-geen-constraints.xsd',
                        help='XSD schema bestand (default: NeTEx-NL-9.3.0 schema)')

    args = parser.parse_args()

    success = validate_xml(args.xml_file, args.schema)
    return 0 if success else 1


if __name__ == '__main__':
    sys.exit(main())
