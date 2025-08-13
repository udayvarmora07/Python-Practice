import socket
from threading import Thread, Lock
from concurrent.futures import ProcessPoolExecutor

print_lock = Lock()

def scan_ip_port(target_ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        connection = s.connect((target_ip, port))
        with print_lock:
            print(f"port {port} is open on ip {target_ip}")
    except:
        pass
    finally:
        s.close()

target_ip = "192.168.10.113"
# for port in range(1,1025):
#     t = Thread(target=scan_ip_port, args=(target_ip, port))
#     t.start()

with ProcessPoolExecutor(max_workers=100) as executor:
    for port in range(1, 1025):
        executor.submit(scan_ip_port, target_ip, port)