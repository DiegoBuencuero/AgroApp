# screens/home_screen.py
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty, NumericProperty, ListProperty
from kivy.metrics import dp
from kivy.uix.label import Label
from kivy.app import App

class CicloCard(BoxLayout):
    nombre_lote = StringProperty("")
    fecha_inicio = StringProperty("")
    superficie_ha = NumericProperty(0)
    ciclo_id = NumericProperty(0)
    cultivo_icon = StringProperty("🌱")

    CULTIVO_COLORS = {
        'maíz': (0.18, 0.49, 0.20, 1),
        'soja': (0.96, 0.65, 0.14, 1),
        'trigo': (0.91, 0.29, 0.24, 1),
        'girasol': (1.0, 0.76, 0.03, 1),
        'sorgo': (0.61, 0.15, 0.69, 1),
    }

    CULTIVO_ICONS = {
        'maíz': '🌽',
        'soja': '🫘',
        'trigo': '🌾',
        'girasol': '🌻',
        'sorgo': '🌱',
    }

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.card_color = self.get_cultivo_color(self.nombre_lote.lower())
        self.cultivo_icon = self.get_cultivo_icon(self.nombre_lote.lower())

    def get_cultivo_color(self, nombre_lote):
        for cultivo, color in self.CULTIVO_COLORS.items():
            if cultivo in nombre_lote:
                return color
        return (0.18, 0.49, 0.20, 1)

    def get_cultivo_icon(self, nombre_lote):
        for cultivo, icon in self.CULTIVO_ICONS.items():
            if cultivo in nombre_lote:
                return icon
        return '🌱'

    def on_click(self):
        app = App.get_running_app()
        sm = app.root
        detalle_screen = sm.get_screen("detalle_ciclo")
        detalle_screen.ciclo_id = self.ciclo_id
        sm.current = "detalle_ciclo"


class HomeScreen(Screen):
    ciclos = ListProperty([])

    def on_enter(self):
        print("HomeScreen: Cargando dashboard...")
        self.mostrar_ciclos()

    def mostrar_ciclos(self):
        if hasattr(self, 'ids') and 'ciclos_container' in self.ids:
            self.ids.ciclos_container.clear_widgets()

        if not self.ciclos:
            self.mostrar_mensaje_vacio()
            return

        for ciclo in self.ciclos:
            try:
                nombre = ciclo.get('nombre_lote', 'Sin nombre')
                fecha = ciclo.get('fecha_inicio', 'Sin fecha')
                superficie = float(ciclo.get('superficie_ha', 0))
                ciclo_id = ciclo.get('id', 0)

                card = CicloCard(
                    nombre_lote=nombre,
                    fecha_inicio=fecha,
                    superficie_ha=superficie,
                    ciclo_id=ciclo_id
                )

                if hasattr(self, 'ids') and 'ciclos_container' in self.ids:
                    self.ids.ciclos_container.add_widget(card)

                print(f"✓ Card creado: {nombre}")

            except Exception as e:
                print(f"✗ Error creando card: {e}")
                import traceback
                traceback.print_exc()

        print(f"✓ Total ciclos mostrados: {len(self.ciclos)}")

    def mostrar_mensaje_vacio(self):
        if hasattr(self, 'ids') and 'ciclos_container' in self.ids:
            container = self.ids.ciclos_container
            container.clear_widgets()

            layout = BoxLayout(orientation='vertical')
            layout.add_widget(Label(text="🌾", font_size=dp(64)))
            layout.add_widget(Label(text="No hay ciclos activos", font_size=dp(24)))
            layout.add_widget(Label(text="Comienza creando tu primer ciclo agrícola para verlo aquí", font_size=dp(16)))

            container.add_widget(layout)

    def show_user_menu(self):
        print("Mostrando menú de usuario...")
