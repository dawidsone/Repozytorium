import cv2

obraz = cv2.imread("kotek.jpg")

if obraz is None:
    print("Błąd: Nie znaleziono pliku.")
else:
    wysokosc, szerokosc = obraz.shape[:2]
    print(f"Wymiary obrazu -> szerokość (x): {szerokosc}, wysokość (y): {wysokosc}")

    try:
        # 4a. Pobranie współrzędnych (x, y) od użytkownika
        x = int(input("Podaj współrzędną x: "))
        y = int(input("Podaj współrzędną y: "))

        # 4b. Walidacja zakresu (indeksy od 0 do wymiar - 1)
        if 0 <= x < szerokosc and 0 <= y < wysokosc:
            # 4c. Ustawienie piksela na czarny (kolejność [y, x] w macierzy!)
            obraz[x, y] = (0, 0, 0)
            print(f"Zmieniono piksel ({x}, {y}) na czarny: {obraz[x, y]}")

            cv2.imshow("Zmodyfikowany obraz", obraz)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        else:
            print(
                f"Błąd: Współrzędne wykraczają poza wymiar zdjęcia! "
                f"Dozwolony zakres: x od 0 do {szerokosc - 1}, y od 0 do {wysokosc - 1}."
            )
    except ValueError:
        print("Błąd: Współrzędne muszą być liczbami całkowitymi.")