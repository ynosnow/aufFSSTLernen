Achtung: Alle Texte innerhalb des Programms sollen in Englisch sein!

Für Hilfe zur Formatierung siehe "Format Specification Mini-Language" im
"string" (nicht "str"!) Kapitel der Python Doc.

Ausführungsbeispiel:

Please enter the first number ->7
Please enter the second number ->27
7 / 27 = 0.26

Erreichbare Punkte: 2
Aufteilung der Punkte:  
1 Punkt für prinzipielle Funktionalität 
1 Punkt für die korrekte Formatierung der Ausgabe.
'''

eingabe1 = float(input("Please enter the first number ->"))
eingabe2 = float(input("Please enter the second number ->"))
ausgabe = eingabe1/eingabe2
print(f"{ausgabe:.2f}")