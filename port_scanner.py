import socket #importuję bibliotekę socket, która pozwala na tworzenie połączeń sieciowych

target = input("Podaj adres IP lub nazwę domeny: ")

try:
    target_ip = socket.gethostbyname(target) #próba przekształcenia nazwy domeny na adres IP przez zapytanie DNS
except socket.gaierror:
    print("Nie można znaleźć hosta. Sprawdź adres i spróbuj ponownie.")
    exit()

start_port = int(input("Podaj od którego portu zacząć: "))
end_port = int(input("Podaj do którego portu skanować: "))

print(f"Skanowanie {target} od portu {start_port} do {end_port}...")

for port in range(start_port, end_port + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #tworzenie gniazda TCP/IP
    s.settimeout(1) #ustawienie limitu czasu na 1 sekundę
    result = s.connect_ex((target_ip, port)) #próba połączenia z danym portem

    if result == 0:
        print(f"Port {port} jest otwarty.")
    s.close() #zamknięcie gniazda po każdej próbie sprawdzenia portu


