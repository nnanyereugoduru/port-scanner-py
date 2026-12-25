import socket
from concurrent.futures import ThreadPoolExecutor

def check(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.2)
    is_open = s.connect_ex((host, port)) == 0
    s.close()
    return port, is_open

def scan(host, ports):
    open_ports = []
    with ThreadPoolExecutor(max_workers=500) as pool:
        for port, is_open in pool.map(lambda p: check(host, p), ports):
            if is_open:
                print(f"Port {port} is OPEN")              # shows results as they're found
                open_ports.append(port)
    return open_ports

print("Scanning...")
print("Open ports:", scan("127.0.0.1", range(1, 53309)))