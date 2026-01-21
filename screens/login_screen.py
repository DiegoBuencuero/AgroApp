# screens/login_screen.py
from utils import auth
from kivy.uix.screenmanager import Screen
from kivy.clock import Clock
from kivy.uix.modalview import ModalView
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from utils import auth_logic

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.loading_popup = None
    
    def show_loading(self, message="Verificando..."):
        """Muestra un popup de carga"""
        if self.loading_popup is None:
            self.loading_popup = ModalView(size_hint=(0.6, 0.3), 
                                          background_color=[0, 0, 0, 0.7],
                                          background='')
            
            content = BoxLayout(orientation='vertical', 
                              padding=20, 
                              spacing=20)
            
            content.add_widget(Label(
                text=message,
                font_size=16,
                color=[1, 1, 1, 1]
            ))
            
            # Spinner simple
            spinner = BoxLayout(orientation='horizontal',
                              size_hint_y=None,
                              height=30,
                              spacing=10)
            
            for i in range(3):
                dot = Label(text='●', 
                           font_size=20,
                           color=[0.18, 0.49, 0.20, 1],
                           opacity=0.3 + i * 0.3)
                spinner.add_widget(dot)
            
            content.add_widget(spinner)
            self.loading_popup.add_widget(content)
        
        self.loading_popup.open()
    
    def hide_loading(self):
        """Oculta el popup de carga"""
        if self.loading_popup:
            self.loading_popup.dismiss()
            self.loading_popup = None
    
    def show_error(self, message):
        """Muestra un mensaje de error temporal"""
        error_label = Label(
            text=message,
            font_size=14,
            color=[0.9, 0.2, 0.2, 1],
            size_hint_y=None,
            height=30,
            halign='center'
        )
        
        # Añadir temporalmente al layout
        if hasattr(self.ids, 'error_container'):
            self.ids.error_container.add_widget(error_label)
            Clock.schedule_once(lambda dt: self.ids.error_container.remove_widget(error_label), 3)
    
    def do_login(self):
        username = self.ids.username_input.text.strip()
        password = self.ids.password_input.text
        
        # Validación básica
        if not username or not password:
            self.show_error("Usuario y contraseña son requeridos")
            return
        
        # Mostrar carga
        self.show_loading()
        
        # Usar Clock para simular proceso asíncrono
        Clock.schedule_once(lambda dt: self._perform_login(username, password), 0.5)
    
    def _perform_login(self, username, password):
        try:
            success, result = auth_logic.login_and_get_ciclos(username, password)

            if success:
                ciclos = result
                print(f"Datos recibidos: {len(ciclos)} ciclos")

                home_screen = self.manager.get_screen("home")
                home_screen.ciclos = ciclos

                # Limpiar campos
                self.ids.username_input.text = ""
                self.ids.password_input.text = ""

                # Cambiar de pantalla
                self.hide_loading()
                self.manager.current = "home"
            else:
                self.hide_loading()
                self.show_error(result)
                self.ids.password_input.text = ""

        except Exception as e:
            self.hide_loading()
            self.show_error(f"Error inesperado: {str(e)}")
            print(f"Login error: {e}")
