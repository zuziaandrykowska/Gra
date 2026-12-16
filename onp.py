wyrazenie = input("Podaj wyrażenie matematyczne: ").strip()

dozwolone_znaki = "0123456789.+-*/() "

if wyrazenie == "":
    print("Błąd: nie wpisano żadnego wyrażenia!")
else:
    blad = False

    for znak in wyrazenie:
        if znak not in dozwolone_znaki:
            if znak.isalpha():
                print(f"Błąd: błędny znak'{znak}'. Podaj same liczby i znaki działań.")
            blad = True
            break

    if not blad:
        kawalki = []
        liczba = ""

        for znak in wyrazenie: 
            if znak == " ":
                continue

            czy_minus_liczby = (
                znak == "-"
                and liczba == ""
                and (len(kawalki) == 0 or kawalki[-1] in "(+-*/")
            )

            if znak.isdigit() or znak == "." or czy_minus_liczby:
                liczba = liczba + znak
            else:
                if liczba != "":
                    kawalki.append(liczba)
                    liczba = ""
                kawalki.append(znak)

        if liczba != "":
            kawalki.append(liczba)

        kolejnosc = {"+": 1, "-": 1, "*": 2, "/": 2}
        onp = []
        stos = []
        blad_onp = False

        for x in kawalki:
            try:
                float(x)
                onp.append(x)
            except ValueError:
                if x == "(":
                    stos.append(x)
                elif x == ")":
                    while stos and stos[-1] != "(":
                        onp.append(stos.pop())
                    if not stos:
                        print("Błąd: brak nawiasu otwierającego '('!")
                        blad_onp = True
                        break
                    stos.pop() 
                else:
                    while stos and stos[-1] != "(" and kolejnosc[stos[-1]] >= kolejnosc[x]:
                        onp.append(stos.pop())
                    stos.append(x)

        if not blad_onp:
            while stos:
                if stos[-1] == "(":
                    print("Błąd: nie zamknięto nawiasu '('!")
                    blad_onp = True
                    break
                onp.append(stos.pop())

        if not blad_onp:
            stos_liczb = []
            blad_licz = False

            for x in onp:
                try:
                    stos_liczb.append(float(x))
                except ValueError:
                    if len(stos_liczb) < 2:
                        print("Błąd: niepoprawne wyrażenie matematyczne!")
                        blad_licz = True
                        break

                    b = stos_liczb.pop()
                    a = stos_liczb.pop()

                    if x == "+":
                        stos_liczb.append(a + b)
                    elif x == "-":
                        stos_liczb.append(a - b)
                    elif x == "*":
                        stos_liczb.append(a * b)
                    elif x == "/":
                        if b == 0:
                            print("Błąd: nie można dzielić przez zero!")
                            blad_licz = True
                            break
                        stos_liczb.append(a / b)

            if not blad_licz:
                if len(stos_liczb) != 1:
                    print("Błąd: niepoprawne wyrażenie matematyczne!")
                else:
                    wynik = stos_liczb[0]
                    if wynik.is_integer():
                        wynik = int(wynik)

                    print("Postać ONP:", " ".join(onp))
                    print("Wynik:     ", wynik) 