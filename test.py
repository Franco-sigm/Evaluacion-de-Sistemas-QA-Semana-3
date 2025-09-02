import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Inicializar el navegador web
driver = webdriver.Chrome()

# Función para ejecutar una prueba
def probar_fuerza(masa, aceleracion, resultado_esperado):
    driver.get("http://localhost:5000/")  # URL de la aplicación Flask
    
    # Llenar formulario
    input_masa = driver.find_element(By.ID, "masa")
    input_masa.clear()
    input_masa.send_keys(masa)

    input_aceleracion = driver.find_element(By.ID, "aceleracion")
    input_aceleracion.clear()
    input_aceleracion.send_keys(aceleracion)

    # Hacer clic en el botón "Calcular"
    btn_calcular = driver.find_element(By.XPATH, "//input[@type='submit']")
    btn_calcular.click()

    # Esperar a que aparezca el <p> con la fuerza
    resultado_pagina = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.XPATH, "//p"))
    ).text

    # Comparar el resultado obtenido con el esperado
    if resultado_pagina == resultado_esperado:
        print(f"✅ Prueba exitosa para masa {masa} y aceleración {aceleracion}")
    else:
        print(f"❌ La prueba falló para masa {masa} y aceleración {aceleracion}. Resultado en página: {resultado_pagina}")

# Ejecutar pruebas
probar_fuerza(2, 9, "18.0")
probar_fuerza(4, 8, "32.0")
probar_fuerza(8, 10, "80.0")



# Cerrar el navegador
driver.quit()
