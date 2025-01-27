import pyaudio
import wave
import numpy as np
# La classe Audio permet de générer du son en fond et un bruitagen dès que le marteau frappe
class Audio:

    # Paramètres
    volume = 0.5
    device_index = 3 # Index du périphérique de sortie
    wav_filename = 'sound/2029.wav'  # Chemin vers votre fichier WAV
    background_music_filename = 'sound/music.wav'

    @staticmethod
    # Fonction pour lire un fichier WAV
    def play_wav_file(filename, volume, device_index):
        wf = wave.open(filename, 'rb')

        p = pyaudio.PyAudio()

        stream = p.open(format=p.get_format_from_width(wf.getsampwidth()),
                        channels=wf.getnchannels(),
                        rate=wf.getframerate(),
                        output=True,
                        output_device_index=device_index)

        data = wf.readframes(1024)
        while data:
            audio_data = np.frombuffer(data, dtype=np.int16)
            audio_data = (audio_data * volume).astype(np.int16)
            data = audio_data.tobytes()
            stream.write(data)
            data = wf.readframes(1024)

        stream.stop_stream()
        stream.close()
        p.terminate()

    @staticmethod
    # Fonction principale où le son est automatiquement joué que l'on appellera dans le main
    def audiomole():
        Audio.play_wav_file(Audio.wav_filename, Audio.volume, Audio.device_index)

    @staticmethod
     # Fonction qui met la musique de fond fond du jeu
    def play_background_music():
        while True:
             Audio.play_wav_file(Audio.background_music_filename, Audio.volume, Audio.device_index)
    
    @staticmethod
    # Fonction qui enlève la musique de fond du jeu
    def stop_background_music():
        Audio.play_music = False
