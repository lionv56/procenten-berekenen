def procenten_programma():
    while True:
        print("\nProcenten Programma - Kies een optie:")
        print("1. Bereken hoeveel een percentage van een getal is.")
        print("2. Bereken hoeveel procent een getal is van een ander getal.")
        print("3. Bereken de toename van een getal met een percentage.")
        print("4. Bereken de afname van een getal met een percentage.")
        print("5. Bereken met hoeveel procent een getal is toegenomen.")
        print("6. Bereken met hoeveel procent een getal is afgenomen.")
        print("7. Bereken de oorspronkelijke hoeveelheid na een toename met een percentage.")
        print("8. Bereken de oorspronkelijke hoeveelheid na een afname met een percentage.")
        print("9. Stop het programma.")
        
        keuze = input("Maak een keuze (1-9): ")
        
        match keuze:
            case "1":
                getal = float(input("Voer het getal in: "))
                percentage = float(input("Voer het percentage in: "))
                resultaat = (percentage / 100) * getal
                print(f"{percentage}% van {getal} is {resultaat:.2f}")
            
            case "2":
                deel = float(input("Voer het deel in: "))
                geheel = float(input("Voer het geheel in: "))
                resultaat = (deel / geheel) * 100
                print(f"{deel} is {resultaat:.2f}% van {geheel}")
            
            case "3":
                getal = float(input("Voer het getal in: "))
                percentage = float(input("Voer het percentage in: "))
                resultaat = getal * (1 + (percentage / 100))
                print(f"{getal} neemt toe met {percentage}%, het resultaat is {resultaat:.2f}")
            
            case "4":
                getal = float(input("Voer het getal in: "))
                percentage = float(input("Voer het percentage in: "))
                resultaat = getal * (1 - (percentage / 100))
                print(f"{getal} neemt af met {percentage}%, het resultaat is {resultaat:.2f}")
            
            case "5":
                oud = float(input("Voer het oude getal in: "))
                nieuw = float(input("Voer het nieuwe getal in: "))
                resultaat = ((nieuw / oud) - 1) * 100
                print(f"Het getal is toegenomen met {resultaat:.2f}%")
            
            case "6":
                oud = float(input("Voer het oude getal in: "))
                nieuw = float(input("Voer het nieuwe getal in: "))
                resultaat = (1 - (nieuw / oud)) * 100
                print(f"Het getal is afgenomen met {resultaat:.2f}%")
            
            case "7":
                nieuw = float(input("Voer het nieuwe getal in: "))
                percentage = float(input("Voer het percentage in: "))
                resultaat = nieuw / (1 + (percentage / 100))
                print(f"De oorspronkelijke hoeveelheid was {resultaat:.2f}")
            
            case "8":
                nieuw = float(input("Voer het nieuwe getal in: "))
                percentage = float(input("Voer het percentage in: "))
                resultaat = nieuw / (1 - (percentage / 100))
                print(f"De oorspronkelijke hoeveelheid was {resultaat:.2f}")
            
            case "9":
                print("Programma gestopt.")
                break
            
            case _:
                print("Ongeldige keuze. Probeer opnieuw.")

# Start het programma
procenten_programma()