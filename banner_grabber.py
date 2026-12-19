import socket

target = input("Введи IP или домен: ")
port = int(input("Введи порт: "))

s = socket.socket()
s.settimeout(2)
s.connect((target, port))

banner = s.recv(1024)  # читаем до 1024 байт
print(banner.decode('utf-8', errors='ignore'))

s.close()

