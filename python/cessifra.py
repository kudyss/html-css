def caesarova_sifra(text: str, posun: int) -> str:
    vysledek = []
    posun = posun % 26

    for znak in text:
        if "A" <= znak <= "Z":
            zaklad = ord("A")
            novy_znak = chr((ord(znak) - zaklad + posun) % 26 + zaklad)
            vysledek.append(novy_znak)
        elif "a" <= znak <= "z":
            zaklad = ord("a")
            novy_znak = chr((ord(znak) - zaklad + posun) % 26 + zaklad)
            vysledek.append(novy_znak)
        else:
            vysledek.append(znak)

    return "".join(vysledek)



zprava = input("Zadejte text k zašifrování: ")
posun = int(input("Zadejte posun ( 1 pro šifrování, -1 pro dešifrování): "))

vysledek = caesarova_sifra(zprava, posun)
print("Výsledek:", vysledek)