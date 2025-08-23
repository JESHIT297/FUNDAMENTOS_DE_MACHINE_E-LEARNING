'''
Script description:
Get and read data from nasa API about space
Nasa API: https://api.nasa.gov/
Dev: Marlon L.
https://api.nasa.gov/neo/rest/v1/neo/3726712?api_key={API_KEY_HERE}
'''

import os
import requests

os.system('clear')

def get_nasa_data(api_key):
    print("::: NASA INFORMATION :::")
    url = f"https://api.nasa.gov/neo/rest/v1/neo/3726712?api_key={api_key}"

    try: 
        # API request
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        nombre_cometa = data['name']
        magnitud_absoluta = data['absolute_magnitude_h']
        
        diametro_km_max = data['estimated_diameter']['kilometers']['estimated_diameter_max']
        diametro_ft_max = data['estimated_diameter']['feet']['estimated_diameter_max']

        print("-" * 30)
        print(f"Nombre del cometa: {nombre_cometa}")
        print(f"Magnitud absoluta: {magnitud_absoluta}")
        print(f"Magnitud absoluta h: {magnitud_absoluta}") 
        print(f"Diámetro máximo estimado en kilómetros (KM): {diametro_km_max:.2f} km") 
        print(f"Diámetro máximo estimado en pies (FT): {diametro_ft_max:.2f} ft") 

        # print(data)
    except requests.exceptions.RequestException as e:
        print(f"Request error: {e}")

NASA_API_KEY = "F7FH92PES7uAMg9BhJhN9QTisuiM8CNiUAUEoe0O"
get_nasa_data(NASA_API_KEY)