import cv2
obraz = cv2.imread("kotek.jpg")
if obraz is None:
    print("Błąd: Nie znaleziono pliku.")
else:
    wysokosc, szerokosc = obraz.shape[:2]
    polowaY = wysokosc // 2
    polowaX = szerokosc // 2
    obraz[0:polowaY, 0:polowaX] = (255, 0, 0)
    cv2.imshow("Zmodyfikowany obraz", obraz)
    cv2.waitKey(0)
    cv2.destroyAllWindows()