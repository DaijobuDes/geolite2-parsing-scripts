import sys
import ipaddress
import maxminddb

MMDB_PATH = 'GeoLite2-ASN.mmdb'

if len(sys.argv) < 2:
    print("Usage: python3 lookup_ip_asn.py <IP_ADDRESS>")
    sys.exit(1)

target_ip = sys.argv[1].strip()

try:
    with maxminddb.open_database(MMDB_PATH) as reader:
        record, prefix_len = reader.get_with_prefix_len(target_ip)

        if record and isinstance(record, dict):
            asn = record.get('autonomous_system_number', 'N/A')
            org = record.get('autonomous_system_organization', 'Unknown Organization')

            # Normalize the host IP and prefix into a strict network CIDR
            network_obj = ipaddress.ip_network(f"{target_ip}/{prefix_len}", strict=False)
            subnet = str(network_obj)

            print(f"\nResults for IP: {target_ip}")
            print("-" * 45)
            print(f"{'ASN Number:':<18} AS{asn}")
            print(f"{'ASN Name:':<18} {org}")
            print(f"{'Matched Subnet:':<18} {subnet}\n")
        else:
            print(f"No ASN record found for IP: {target_ip}")

except ValueError:
    print(f"Error: '{target_ip}' is not a valid IP address.")
except FileNotFoundError:
    print(f"Error: Database file '{MMDB_PATH}' not found.")
