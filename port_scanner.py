import socket
import sys

def scan_ports(host, ports):
    print(f"Сканирую {host}...")
    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)  # ждем 0.5 секунды
        result = s.connect_ex((host, port))
        if result == 0:
            print(f"[+] Порт {port} ОТКРЫТ")
        else:
            print(f"[-] Порт {port} закрыт")
        s.close()

if __name__ == "__main__":
    target = input("Введи домен или IP (например, google.com): ")
    ports = [22, 80, 443, 3306, 8080]  # стандартные порты
    try:
        ip = socket.gethostbyname(target)
        print(f"IP адрес: {ip}")
        scan_ports(ip, ports)
    except socket.gaierror:
        print("Не удалось resolve имя. Проверь домен или интернет.")

