from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def iniciar_navegador():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(options=options)
    return driver

def fazer_login(driver, url, usuario, senha):
    driver.get(url)
    time.sleep(2)

    input_usuario = driver.find_element(By.NAME, "username")
    input_senha = driver.find_element(By.NAME, "password")

    input_usuario.send_keys(usuario)
    input_senha.send_keys(senha)
    input_senha.send_keys(Keys.RETURN)

    time.sleep(3)

def coletar_dados(driver):
    elementos = driver.find_elements(By.CLASS_NAME, "item")

    dados = []
    for el in elementos:
        dados.append(el.text)

    return dados

def main():
    url = "https://exemplo.com/login"
    usuario = "meu_usuario"
    senha = "minha_senha"

    driver = iniciar_navegador()

    try:
        fazer_login(driver, url, usuario, senha)
        dados = coletar_dados(driver)

        for d in dados:
            print(d)

    finally:
        driver.quit()

if __name__ == "__main__":
    main()