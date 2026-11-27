import socket

# Server configuration
HOST = "127.0.0.1"
PORT = 5000

def resolve_domain(domain):
    try:
        # Resolve domain name into IPv4 addresses
        hostname, aliases, ip_addresses = socket.gethostbyname_ex(domain)

        if ip_addresses:
            return f"SUCCESS: {domain} resolved to {', '.join(ip_addresses)}"

        return f"ERROR: No IPv4 address found for {domain}"

    except socket.gaierror:
        return f"ERROR: Unable to resolve domain {domain}"


# Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Allow address reuse
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# Bind the socket to the host and port
server_socket.bind((HOST, PORT))

# Listen for client connections
server_socket.listen(5)

print("DNS Server started successfully.")
print(f"Server listening on {HOST}:{PORT}")

try:
    while True:
        # Accept client connection
        client_socket, client_address = server_socket.accept()

        with client_socket:
            print(f"\nConnected to client: {client_address}")

            # Receive domain name from client
            input_stream = client_socket.makefile("r", encoding="utf-8")
            domain = input_stream.readline().strip()

            if not domain:
                continue

            print(f"Received domain query: {domain}")

            # Resolve the domain
            result = resolve_domain(domain)

            # Send result back to client
            client_socket.sendall((result + "\n").encode("utf-8"))

            print(f"Response sent: {result}")

except KeyboardInterrupt:
    print("\nDNS Server stopped.")

finally:
    server_socket.close()