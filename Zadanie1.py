import cv2
image = cv2.imread('kotek.jpg')
if image is None:
    print("Nie można wczytać obrazu.")
else:
    b,g,r = image[0,0]
    print(f"Wartości kanałów BGR dla piksela (0,0): B = {b}, G = {g}, R = {r}")
    
