import cv2

obraz = cv2.imread("kotek.jpg")

if obraz is None:
    print("Błąd: Nie znaleziono pliku.")
else:
    # 11a. Zamiana obrazu na skalę szarości (jasność) i przeszukanie całej macierzy
    szary = cv2.cvtColor(obraz, cv2.COLOR_BGR2GRAY)
    min_jasnosc, max_jasnosc, min_poz, max_poz = cv2.minMaxLoc(szary)

    # max_poz zwraca współrzędne w kolejności (x, y)
    x, y = max_poz
    b, g, r = obraz[y, x]

    # 11b. Wyświetlenie współrzędnych oraz wartości jasności i koloru
    print(f"Najjaśniejszy piksel znajduje się w punkcie (x, y): ({x}, {y})")
    print(f"Wartość jasności (0–255): {int(max_jasnosc)}")
    print(f"Kolor piksela w oryginale -> R: {r}, G: {g}, B: {b}")