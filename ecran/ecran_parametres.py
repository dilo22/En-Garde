import tkinter as tk
from tkinter import ttk
import pygame
from theme import Theme

langues = {
    'fr': {
        'Réglages_du_son': "Réglages du son",
        'Réglages_du_thème': "Réglages du thème",
        'Langue': "Langue"
    },
    'en': {
        'Réglages_du_son': "Sound Settings",
        'Réglages_du_thème': "Theme Settings",
        'Langue': "Language"
    }
}

class SoundSettings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.volume = 50  # Valeur du volume par défaut
        return cls._instance

    def set_volume(self, volume):
        self.volume = volume

    def get_volume(self):
        return self.volume

class Parametres(tk.Tk):
    def __init__(self, sound_settings, langue='fr'):
        super().__init__()
        self.geometry("400x300")
        self.title("Paramètres du jeu")

        self.langue = langue  # Stockage de la langue actuelle
        self.sound_settings = sound_settings

        # Création des boutons
        self.btn_sound = ttk.Button(self, text="", command=self.open_sound_settings)
        self.btn_sound.pack(pady=20)

        self.btn_theme = ttk.Button(self, text="", command=self.open_theme)
        self.btn_theme.pack(pady=20)

        self.btn_language = ttk.Button(self, text="", command=self.open_langue)
        self.btn_language.pack(pady=20)

        self.update_interface()  # Initialiser l'interface avec la langue actuelle

        # Charger le son avec pygame
        self.audio_file_path = "son/music.mp3"
        self.play_sound_background(self.audio_file_path)

    def update_interface(self):
        # Obtention des textes de l'interface selon la langue
        texts = langues[self.langue]

        # Mise à jour du texte des boutons
        self.btn_sound['text'] = texts['Réglages_du_son']
        self.btn_theme['text'] = texts['Réglages_du_thème']
        self.btn_language['text'] = texts['Langue']

    def open_langue(self):
        langue_window = tk.Toplevel(self)
        langue_window.geometry("200x150")
        langue_window.title("Langue")

        label_langue = tk.Label(langue_window, text="Choisir la langue:", font=("Verdana", 10))
        label_langue.pack(pady=5)

        # Options de langue disponibles
        langue_options = ttk.Combobox(langue_window, values=list(langues.keys()))
        langue_options.pack(pady=5)
        langue_options.set(self.langue)  # Langue actuelle sélectionnée par défaut

        def changer_langue():
            selected_langue = langue_options.get()
            if selected_langue in langues:
                self.langue = selected_langue
                self.update_interface()  # Mettre à jour l'interface avec la nouvelle langue
                langue_window.destroy()  # Fermer la fenêtre de sélection de langue
            else:
                print("Langue non disponible")
            self.update_interface()


        button_apply_langue = ttk.Button(langue_window, text="Appliquer", command=changer_langue)
        button_apply_langue.pack(pady=10)


    def open_theme(self):
        theme_window = Theme()

    def open_sound_settings(self):
        sound_window = tk.Toplevel(self)
        sound_window.geometry("300x200")
        sound_window.title("Réglages du son")

        label_sound = tk.Label(sound_window, text="Réglages du son", font=("Verdana", 12, "bold"))
        label_sound.pack(pady=10)

        self.scale_volume = ttk.Scale(sound_window, from_=0, to=100, length=200, orient="horizontal")
        self.scale_volume.set(self.sound_settings.get_volume())
        self.scale_volume.pack(pady=5)
        self.scale_volume.bind("<ButtonRelease-1>", self.change_volume)

        button_apply = ttk.Button(sound_window, text="Appliquer", command=sound_window.destroy)
        button_apply.pack(pady=10)

    def play_sound_background(self, audio_file):
        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.load(audio_file)
        pygame.mixer.music.play(-1)

    def change_volume(self, event):
        volume = self.scale_volume.get()
        pygame.mixer.music.set_volume(volume / 100)

if __name__ == "__main__":
    sound_settings = SoundSettings()
    app = Parametres(sound_settings)
    app.mainloop()
