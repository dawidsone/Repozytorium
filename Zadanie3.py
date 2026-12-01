import cv2
obraz = cv2.imread("kotek.jpg", cv2.IMREAD_COLOR)
if obraz is None:
    print("Błąd: Nie udało się wczytać obrazu.")
else:
    (h, w) = obraz.shape[:2]
    (cX, cY) = (w // 2, h // 2)
    print(f"Środek obrazu: ({cX}, {cY})")  
    b, g, r = obraz[cY, cX]
    print(f"Kolor piksela w środku -> R: {r}, G: {g}, B: {b} (BGR: [{b}, {g}, {r}])")
