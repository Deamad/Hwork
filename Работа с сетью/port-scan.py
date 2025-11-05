import socket
import threading
from typing import List, Tuple


PORTS_TO_SCAN = [22, 80, 443, 8080]
TIMEOUT = 2 

def scan_port(ip: str, port: int) -> bool: #Проверка открытых прортов True or False

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(TIMEOUT)
            result = sock.connect_ex((ip, port))
            return result == 0  # 0 означает успешное подключение
    except (socket.gaierror, socket.timeout, OSError):
        return False

def scan_ip(ip: str): #Сканирование Ip адресов по заданному списку
   
    print(f"\n[*] Сканирование IP: {ip}")
    open_ports = []
    
    for port in PORTS_TO_SCAN:
        if scan_port(ip, port):
            print(f"  [+] Порт {port} открыт")
            open_ports.append(port)
        else:
            print(f"  [-] Порт {port} закрыт/фильтруется")
    
    if open_ports:
        print(f"[!] Открытые порты на {ip}: {open_ports}")
    else:
        print(f"[+] На {ip} нет открытых портов из списка.")


def main():
    # Список  IP-адресов
    targets: List[str] = [
        "192.168.31.1",
        "8.8.8.8",
        "192.168.31.3",
        "192.168.31.14",
        "192.168.31.113",
        "192.168.31.118",
        "192.168.31.148"
    ]
    
    print(f"Начало сканирования {len(targets)} целей...\n")
    
    # Сканируем каждый IP
    for ip in targets:
        scan_ip(ip)
        print("-! * 40")
    
    print("\nСканирование завершено.")

if __name__ == "__main__":
    main()