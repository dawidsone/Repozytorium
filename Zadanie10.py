import cv2

obraz = cv2.imread("kotek.jpg")

if obraz is None:
    print("Błąd: Nie znaleziono pliku.")
else:
    # 10a. Pobranie wartości pikseli w dwóch punktach (kolejność [y, x], format BGR)
    b1, g1, r1 = obraz[50, 50]
    b2, g2, r2 = obraz[200, 200]

    print(f"Piksel (50, 50)   -> R: {r1}, G: {g1}, B: {b1}")
    print(f"Piksel (200, 200) -> R: {r2}, G: {g2}, B: {b2}")

    # 10b. Obliczenie różnic w wartościach R, G, B
    # Rzutujemy na int(), aby uniknąć błędów przepełnienia typu uint8 (0–255)
    roznica_r = abs(int(r1) - int(r2))
    roznica_g = abs(int(g1) - int(g2))
    roznica_b = abs(int(b1) - int(b2))

    print(f"Różnice -> R: {roznica_r}, G: {roznica_g}, B: {roznica_b}")