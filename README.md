# Port Scanner (Python)

Projekt tworzony w ramach nauki cyberbezpieczeństwa i podstaw sieci komputerowych.

Aplikacja umożliwia skanowanie portów TCP na wskazanym hoście (adres IP lub domena) w celu identyfikacji otwartych portów.

---

### Funkcjonalności
- skanowanie portów TCP w wybranym zakresie
- obsługa adresów IP oraz nazw domen (DNS)
- wykrywanie otwartych portów
- wykorzystanie timeoutu dla przyspieszenia skanowania
- obsługa błędów (np. niepoprawny host)

---

### Jak działa
Program wykorzystuje bibliotekę `socket` w Pythonie.  
Dla każdego portu wykonywana jest próba połączenia TCP — jeśli zakończy się sukcesem, port uznawany jest za otwarty.

---

### Technologie
- Python  
- socket  
- TCP/IP  
- podstawy networkingu  

---

