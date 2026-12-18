import socket

def check_port(ip, port):
    s = socket.socket()
    s.settimeout(1)
    result = s.connect_ex((ip, port))
    if result == 0:
        print(f"Порт {port} открыт")
    else:
        print(f"Порт {port} закрыт")
    s.close()

target = input("Введи домен или IP: ")
ip = socket.gethostbyname(target)

ports_input = input("Введи порты через запятую: ")
ports = ports_input.split(",")

for port in ports:
    check_port(ip, int(port))
