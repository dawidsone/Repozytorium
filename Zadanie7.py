import cv2
obraz = cv2.imread("kotek.jpg")
if obraz is None:
    print("Błąd: Nie znaleziono pliku.")
else:
    wysokosc, szerokosc = obraz.shape[:2]
    krokY = wysokosc // 3
    krokX = szerokosc // 3
    srodek = obraz[krokY:krokY*2, krokX:krokX*2]
    cv2.imshow("Oryginalny obraz", obraz)
    cv2.imshow("Wycięty fragment", srodek)
    cv2.waitKey(0)
    cv2.destroyAllWindows()