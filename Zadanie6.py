import cv2
obraz = cv2.imread("kotek.jpg", cv2.IMREAD_COLOR)
if obraz is None:
    print("Błąd: Nie udało się wczytać obrazu.")
else:
    cv2.namedWindow("Okno - Kolor skalowane", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Okno - Kolor skalowane", 800, 600)
    cv2.imshow("Okno - Kolor skalowane", obraz)
    cv2.waitKey(0)
    cv2.destroyAllWindows()