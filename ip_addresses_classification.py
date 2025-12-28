import ipaddress

def classify_ip(ip_str):
    try:
        ip = ipaddress.ip_address(ip_str)

        print(f"\nIP Address: {ip}")
        print(f"Version: IPv{ip.version}")

        if ip.is_private:
            print("Private")
        elif ip.is_global:
            print("Type: Public")

        if ip.is_loopback:
            print("Special: Loopback")

    except ValueError:
        print("Invalid IP address")


def main():
    while True:
        ip_input = input("\nEnter IP (or q to quit): ").strip()
        if ip_input.lower() == "q":
            break
        classify_ip(ip_input)


if __name__ == "__main__":
    main()

