import pyttsx3
import pywhatkit
import wikipedia
import os

# CONFIGURAR VOZ
engine = pyttsx3.init()

engine.setProperty('rate', 150)

def hablar(texto):
    print("\nAsistente:", texto)
    engine.say(texto)
    engine.runAndWait()

def ejecutar_comando(comando):

    comando = comando.lower()

    # ABRIR WORD
    if "abrir word" in comando:
        hablar("Abriendo Word")
        os.system("start winword")

    # ABRIR REPRODUCTOR
    elif "abrir reproductor" in comando:
        hablar("Abriendo reproductor")
        os.system("start wmplayer")

    # ABRIR NAVEGADOR
    elif "abrir navegador" in comando:
        hablar("Abriendo navegador")
        os.system("start chrome")

    # BUSCAR EN INTERNET
    elif "buscar" in comando:

        busqueda = comando.replace("buscar", "")

        hablar(f"Buscando {busqueda}")

        pywhatkit.search(busqueda)

        try:
            resultado = wikipedia.summary(busqueda, sentences=2)

            print("\nResultado encontrado:\n")
            print(resultado)

            hablar("Encontré lo siguiente")
            hablar(resultado)

        except:
            hablar("No encontré información")

    # APAGAR EQUIPO
    elif "apagar equipo" in comando:
        hablar("Apagando equipo en 5 segundos")
        os.system("shutdown /s /t 5")

    # CANCELAR APAGADO
    elif "cancelar apagado" in comando:
        hablar("Cancelando apagado")
        os.system("shutdown /a")

    # SALIR
    elif "salir" in comando:
        hablar("Hasta luego")
        return False

    else:
        hablar("Comando no reconocido")

    return True


# PROGRAMA PRINCIPAL
hablar("Asistente virtual iniciado")

activo = True

while activo:

    print("\nEscribe un comando:")
    comando = input(">> ")

    activo = ejecutar_comando(comando)