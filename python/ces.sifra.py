def sifruj_na_ascii(text, posun):
    vysledek = []

    for znak in text:
        kod = ord(znak) + posun
        vysledek.append(str(kod))

    return " ".join(vysledek)


def desifruj_z_ascii(text, posun):
    vysledek = []
    aktualni_cislo = ""

    for znak in text:
        if znak != " ":
            aktualni_cislo = aktualni_cislo + znak
        else:
            if aktualni_cislo != "":
                kod = int(aktualni_cislo) - posun
                vysledek.append(chr(kod))
                aktualni_cislo = ""

    if aktualni_cislo != "":
        kod = int(aktualni_cislo) - posun
        vysledek.append(chr(kod))

    return "".join(vysledek)


rezim = input("šifrování (s) nebo dešifrování (d): ")
zprava = input("Zadejte text: ")
posun = int(input("Zadej posun (0 pro cisty ASCII kod): "))

if rezim == "s":
    vysledek = sifruj_na_ascii(zprava, posun)
    print("Vysledek:", vysledek)
elif rezim == "d":
    vysledek = desifruj_z_ascii(zprava, posun)
    print("Vysledek:", vysledek)
else:
    print("Neplatna volba.")