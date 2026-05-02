import sys, socket
from concurrent.futures import ThreadPoolExecutor

def scan(host, port, timeout=0.5):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            if s.connect_ex((host, port)) == 0:
                return port
    except OSError:
        return None

def main(host, start, end):
    print(f"Scanning {host} ports {start}-{end}...")
    with ThreadPoolExecutor(max_workers=200) as ex:
        results = ex.map(lambda p: scan(host, p), range(start, end+1))
    open_ports = [p for p in results if p]
    if open_ports:
        print("Open ports:")
        for p in open_ports: print(f"  {p}")
    else:
        print("No open ports found.")

if __name__ == '__main__':
    if len(sys.argv) != 4:
        print("Usage: python main.py <host> <start> <end>"); sys.exit(1)
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))