import cv2
obraz = cv2.imread("kotek.jpg", cv2.IMREAD_COLOR)
if obraz is None:
    print("Błąd: Nie udało się wczytać obrazu.")
else:
    obrazPo = obraz.copy()
    h, w = obraz.shape[:2]
    obrazPo[h-1, w-1] = [0, 0, 255]
cv2.imshow("Obraz przed zmianą", obraz)
cv2.imshow("Obraz po zmianie", obrazPo)
cv2.waitKey(0)
cv2.destroyAllWindows()
