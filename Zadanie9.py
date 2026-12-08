import cv2
obraz = cv2.imread("kotek.jpg")
if obraz is None:
    print("Błąd: Nie znaleziono pliku.")
else:
    obrazPo = obraz.copy()
    obrazPo[50:100,50:100] = (255,255,255)
    cv2.imshow("Oryginalny obraz", obraz)
    cv2.imshow("Zmodyfikowany obraz", obrazPo)
    cv2.waitKey(0)
    cv2.destroyAllWindows()    