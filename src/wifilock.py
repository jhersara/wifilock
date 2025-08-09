# WifiLock ver: 0.0.8.25
# Autor: jhersara
# Github: https://github.com/jhersara/wifilock
# Licence: MIT
# Copyright (c) 2018 jhersara

import platform 
import subprocess
import sys

# Funcion que crea el hotspot para windows
def create_hotspot_windows(ssid, password):
    print(f"Creando un Hotspot en windows con SSID: {ssid}")
    try:
        # Desactivar un hotspot existente si lo hay
        subprocess.run(["netsh", "wlan", "stop", "hostednetwork"], check=False, capture_output=True)
        subprocess.run(["netsh", "wlan", "set", "hostednetwork", "mode=allow", f"ssid={ssid}", f"key={password}"], check=True, capture_output=True)
        subprocess.run(["netsh", "wlan", "start", "hostednetwork"], check=True, capture_output=True)

        print("Hotspot de window creado correctamente...")
        print("Recuerda que debes compartir tu conexion a internet (si la tienes) a la 'Red de area ocal *X creada por el hotspot'")
    
    except subprocess.CalledProcessError as e:
        print(f"Error al crear el hotspot en windows: {e}")
        print(f"Salida del error: {e.stderr.decode()}")

    except Exception as e:
        print(f"Ocurrio un error inesperado en windows: {e}")



# Controlador de Plataforma
def main():
    if len(sys.argv) != 3:
        print("Uso: python wifilock.py <SSID> <PASSWORD>")
        sys.exit
    
    ssid = sys.argv[1]
    password = sys.argv[2]

    create_hotspot_windows(ssid, password)


if __name__ == "__main__":
    main()