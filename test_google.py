from selenium import webdriver
from selenium.webdriver.common.by import By

# Configuración del driver (usaremos Chrome)
driver = webdriver.Chrome()

try:
    # 1. Abrir la página
    driver.get("https://www.google.com")
    print("Página abierta correctamente.")

    # 2. Verificar que el botón de búsqueda existe
    search_button = driver.find_element(By.NAME, "btnK")
    
    if search_button:
        print("Test Pasado: El botón de búsqueda está presente.")
    
except Exception as e:
    print(f"Test Fallido: Error encontrado -> {e}")

finally:
    # Cerrar el navegador
    driver.quit()