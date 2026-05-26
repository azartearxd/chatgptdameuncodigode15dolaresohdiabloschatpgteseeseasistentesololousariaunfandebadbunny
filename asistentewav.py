import speech_recognition as sr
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

def reconocer_audio(archivo):

    recognizer = sr.Recognizer()

    with sr.AudioFile(archivo) as source:

        audio = recognizer.record(source)

        try:
            texto = recognizer.recognize_google(audio, language="es-ES")

            print("\nComando reconocido:", texto)

            return texto.lower()

        except:
            hablar("No pude entender el audio")
            return ""

def ejecutar_comando(comando):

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

            print("\nResultado:\n")
            print(resultado)

            hablar(resultado)

        except:
            hablar("No encontré información")

    # APAGAR EQUIPO
    elif "apagar equipo" in comando:
        hablar("Apagando equipo")
        os.system("shutdown /s /t 5")

    # CANCELAR APAGADO
    elif "cancelar apagado" in comando:
        hablar("Cancelando apagado")
        os.system("shutdown /a")

    else:
        hablar("Comando no reconocido")


# INICIO
hablar("Asistente virtual iniciado")

archivo = "comando.wav"

comando = reconocer_audio(archivo)

if comando != "":
    ejecutar_comando(comando)