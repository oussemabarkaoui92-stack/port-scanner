import socket

target = input("Enter IP address: ")

print(f"\nScanning {target}...\n")

for port in [21, 22, 23, 25, 53, 80, 110, 443]:

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    sock.settimeout(1)

    result = sock.connect_ex((target, port))

    if result == 0:
        print(f"Port {port} OPEN")
    else:
        print(f"Port {port} CLOSED")

    sock.close()