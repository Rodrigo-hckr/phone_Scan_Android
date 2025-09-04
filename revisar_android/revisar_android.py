import subprocess

def ejecutar_comando(comando):
    resultado = subprocess.run(comando, shell=True, capture_output=True, text=True)
    return resultado.stdout.strip()

def revisar_android():
    print(" Verificando dispositivo Android...\n")
    
    dispositivos = ejecutar_comando("adb devices")
    print("Dispositivos conectados: \n", dispositivos)
    
    apps = ejecutar_comando("adb shlell pm list packages")
    print("\n Apps instaladas: \n", apps[:500], "...")
    
    procesos = ejecutar_comando("adb shell ps")
    print("\n Procesos en ejecución: \n", procesos[:500], "...")
    
    bateria = ejecutar_comando("adb shell dumpsys batterystats")
    print("\n Estadisitcas de bateria:\n", bateria[:500], "...")
    
    permisos = ejecutar_comando("adb shell dumpsys package")
    print("\n Permisos de las apps:\n", permisos[:500], "...")
    
    revisar_android()