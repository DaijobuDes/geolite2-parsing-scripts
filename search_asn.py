import sys
import maxminddb

MMDB_PATH = 'GeoLite2-ASN.mmdb'

if len(sys.argv) < 2:
    print("Usage: python3 search_asn.py <search_term>")
    sys.exit(1)

search_term = sys.argv[1].lower()
asn_matches = {}

with maxminddb.open_database(MMDB_PATH) as reader:
    for network, record in reader:
        if isinstance(record, dict):
            org = record.get('autonomous_system_organization')
            asn = record.get('autonomous_system_number')

            if org and search_term in org.lower():
                if asn not in asn_matches:
                    asn_matches[asn] = {'org': org, 'count': 0}
                asn_matches[asn]['count'] += 1

# Print results
if not asn_matches:
    print(f"No ASNs found matching '{sys.argv[1]}'.")
else:
    print(f"\nFound {len(asn_matches)} matching ASN(s) for '{sys.argv[1]}':\n")
    print(f"{'ASN':<12} {'SUBNETS':<10} {'ORGANIZATION NAME'}")
    print("-" * 60)

    # Sort results by ASN number
    for asn in sorted(asn_matches.keys()):
        data = asn_matches[asn]
        print(f"AS{asn:<10} {data['count']:<10} {data['org']}")
