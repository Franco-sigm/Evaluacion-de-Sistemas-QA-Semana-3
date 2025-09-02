import time 
from selenium import webdriver 
from selenium.webdriver.common.keys import Keys 
 
# Inicializar el navegador web 
driver = webdriver.Chrome() 
 
 

# Función para ejecutar una prueba orbital 
def probar_fuerza(masa, aceleracion, resultado_esperado): 
    driver.get("http://localhost:5000/")  # URL de la aplicación Flask 
    time.sleep(2)  # Esperar a que la página se cargue completamente 
 
    input_masa = driver.find_element("id","masa") 
    input_masa.clear() 
    input_masa.send_keys(masa) 
 
    input_aceleracion = driver.find_element("id","aceleracion") 
    input_aceleracion.clear() 
    input_aceleracion.send_keys(aceleracion) 
 
    # Hacer clic en el botón "Calcular" 
    btn_calcular = driver.find_element("xpath","//input[@type='submit']") 
    btn_calcular.click() 
    time.sleep(2)  # Esperar a que la página se actualice
 
    # Obtener el resultado de la página 
    resultado_pagina = driver.find_element("xpath","//p").text 
 
    # Comparar el resultado obtenido con el esperado 
    if resultado_pagina == resultado_esperado: 
        print(f"Prueba exitosa para masa {masa} y aceleración {aceleracion}") 
    else: 
        print(f"La prueba falló para masa {masa} y aceleración {aceleracion}") 
 
 
probar_fuerza(2, 9, "18.0") 
probar_fuerza(8, -10, "-80.0")
probar_fuerza(2, -9, "18.0")
probar_fuerza(8, -10, "-80.0")

driver.quit()

