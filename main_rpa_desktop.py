import pyautogui
import time

def abrir_bloco_notas():
    pyautogui.press('win')
    time.sleep(1)

    pyautogui.write('bloco de notas')
    time.sleep(1)

    pyautogui.press('enter')
    time.sleep(2)

def escrever_texto():
    pyautogui.write('Isso é um RPA desktop automatizado com Python!', interval=0.05)
    time.sleep(1)

def salvar_arquivo():
    pyautogui.hotkey('ctrl', 's')
    time.sleep(1)

    pyautogui.write('rpa_exemplo.txt')
    time.sleep(1)

    pyautogui.press('enter')

def main():
    print("Começando em 5 segundos... não mexa no mouse!")
    time.sleep(5)

    abrir_bloco_notas()
    escrever_texto()
    salvar_arquivo()

if __name__ == "__main__":
    main()