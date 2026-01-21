# main.py
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, FadeTransition
from kivy.lang import Builder
from kivy.core.window import Window
from screens.detalle_ciclo import DetalleCicloScreen

# Configuración de ventana para móvil
Window.size = (360, 640)

from screens.login_screen import LoginScreen
from screens.home_screen import HomeScreen


class MainApp(App):
    def build(self):
        # Configurar tema
        self.title = "AgroDashboard"
        
        # Cargar archivos KV
        Builder.load_file("kv/login_screen.kv")
        Builder.load_file("kv/home_screen.kv")
        Builder.load_file("kv/detalle_ciclo.kv")
        print("[DEBUG] Cargado detalle_ciclo.kv ✅")

        
        # Crear ScreenManager con transición
        sm = ScreenManager(transition=FadeTransition())
        sm.add_widget(LoginScreen(name="login"))
        sm.add_widget(HomeScreen(name="home"))
        sm.add_widget(DetalleCicloScreen(name="detalle_ciclo"))

        
        return sm
    
    def on_start(self):
        """Se ejecuta cuando la app inicia"""
        print("AgroDashboard iniciado")

if __name__ == "__main__":
    MainApp().run()