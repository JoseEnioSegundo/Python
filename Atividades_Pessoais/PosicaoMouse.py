import pyautogui
import time

# Exibe a posição atual do mouse a cada segundo
while True:
    x, y = pyautogui.position()  # obtém a posição do mouse
    print(f"Posição do mouse: x={x}, y={y}")
    time.sleep(5)  # espera 1 segundo antes de mostrar a próxima posição