import sys
import maxminddb

if len(sys.argv) < 2:
    print("Usage: python3 dump_subnets_asn.py <ASN> <ASN> ...")
    sys.exit(1)

MMDB_PATH = 'GeoLite2-ASN.mmdb'
TARGET_ASNS = [x for x in sys.argv[1:]]

org_name = None
subnets = []

with maxminddb.open_database(MMDB_PATH) as reader:
    for network, record in reader:
        if isinstance(record, dict):
            if record.get('autonomous_system_number') in [int(x) for x in TARGET_ASNS]:
                # Capture the org name from the first matching record
                if not org_name:
                    org_name = record.get('autonomous_system_organization', 'Unknown Organization')


                subnets.append(str(network))

print(f"# ==========================================")
print(f"# Blocklist for AS{', '.join(TARGET_ASNS)}")
print(f"# Total Subnets: {len(subnets)}")
print(f"# ==========================================\n")

# Print NGINX directives
for subnet in subnets:
    print(f"deny {subnet};")
