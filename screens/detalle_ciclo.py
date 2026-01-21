# screens/detalle_ciclo.py
from kivy.uix.screenmanager import Screen
from kivy.clock import Clock
from kivy.uix.modalview import ModalView
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.metrics import dp
from kivy.graphics import Color, Rectangle, Line
from kivy.properties import BooleanProperty, StringProperty, NumericProperty, ListProperty, DictProperty
import utils.auth as auth

class PhaseHeader(BoxLayout):
    phase_type = StringProperty("")
    start_date = StringProperty("")
    is_open = BooleanProperty(True)
    status_text = StringProperty("")
    status_color = ListProperty([1, 1, 1, 1])
    icon = StringProperty("📋")

    def __init__(self, phase_type, start_date, is_open, **kwargs):
        super().__init__(**kwargs)
        self.phase_type = phase_type
        self.start_date = start_date
        self.is_open = is_open
        self.icon = self.get_phase_icon(phase_type)
        self.status_text = "● ABIERTA" if is_open else "● CERRADA"
        self.status_color = (0.2, 0.8, 0.3, 1) if is_open else (0.8, 0.2, 0.2, 1)

    def get_phase_icon(self, phase_type):
        icons = {
            'preparación': '🛠️',
            'siembra': '🌱',
            'crecimiento': '🌿',
            'cosecha': '🌾',
            'post-cosecha': '📦'
        }
        return icons.get(phase_type.lower(), '📋')


class ActivityItem(BoxLayout):
    is_expanded = BooleanProperty(False)
    activity_data = DictProperty({})
    tipo = StringProperty("")
    fecha = StringProperty("")
    costo_total = NumericProperty(0)
    desecado = BooleanProperty(False)
    insumos_count = NumericProperty(0)
    icon = StringProperty("📝")
    insumos = ListProperty([])

    def __init__(self, activity_data, **kwargs):
        super().__init__(**kwargs)
        self.activity_data = activity_data
        self.tipo = activity_data.get("tipo", "")
        self.fecha = activity_data.get("fecha", "")
        self.costo_total = float(activity_data.get("costo_total", 0))
        self.desecado = activity_data.get("desecado", False)
        self.insumos_count = activity_data.get("insumos_count", 0)
        self.insumos = activity_data.get("insumos", [])
        self.icon = self.get_activity_icon(self.tipo)

    def get_activity_icon(self, activity_type):
        icons = {
            'siembra': '🌱',
            'aplicación': '💧',
            'fertilización': '🌾',
            'cosecha': '🌻',
            'pulverización': '☁️',
            'riego': '💦',
            'labranza': '🚜'
        }
        return icons.get(activity_type.lower(), '📝')

    def toggle_expand(self, instance):
        self.is_expanded = not self.is_expanded
        instance.text = "▲" if self.is_expanded else "▼"
        self.ids.expanded_box.opacity = 1 if self.is_expanded else 0
        self.ids.expanded_box.height = dp(80) if self.is_expanded else 0
        self.height = dp(160) if self.is_expanded else dp(80)

    def show_context_menu(self):
        print(f"Menú contextual para: {self.tipo}")


class DetalleCicloScreen(Screen):
    ciclo_id = None
    timeline_data = []

    def on_enter(self):
        if self.ciclo_id:
            self.ids.timeline_container.clear_widgets()
            self.show_loading("Cargando línea de tiempo...")
            Clock.schedule_once(lambda dt: self.load_timeline(), 0.3)

    def show_loading(self, message="Cargando..."):
        self.loading_popup = ModalView(size_hint=(0.6, 0.3), background_color=(0, 0, 0, 0.7))
        box = BoxLayout(orientation='vertical', padding=20, spacing=10)
        box.add_widget(Label(text=message, font_size=16, color=(1, 1, 1, 1)))
        self.loading_popup.add_widget(box)
        self.loading_popup.open()

    def hide_loading(self):
        if hasattr(self, 'loading_popup') and self.loading_popup:
            self.loading_popup.dismiss()

    def load_timeline(self):
        try:
            response = auth.get(f"/ciclo/{self.ciclo_id}/actividades-timeline/")
            if response.status_code == 200:
                self.timeline_data = response.json()
                self.render_timeline()
            else:
                self.show_error("Error al cargar actividades")
        except Exception as e:
            print("[ERROR timeline]:", e)
            self.show_error("Error de conexión")
        finally:
            self.hide_loading()

    def render_timeline(self):
        container = self.ids.timeline_container
        container.clear_widgets()

        with container.canvas.before:
            Color(0.98, 0.98, 0.98, 1)
            container.rect = Rectangle(pos=container.pos, size=container.size)
            container.bind(pos=self.update_bg, size=self.update_bg)

        with container.canvas:
            Color(0.9, 0.9, 0.9, 0.5)
            self.timeline_line = Line(points=[dp(40), 0, dp(40), container.height], width=2)

        for fase in self.timeline_data:
            phase_header = PhaseHeader(
                phase_type=fase['fase_tipo'],
                start_date=fase['fecha_inicio'],
                is_open=fase.get('fase_estado') == 'abierta'
            )
            container.add_widget(phase_header)

            for act in fase.get('actividades', []):
                activity_item = ActivityItem(act)
                container.add_widget(activity_item)

            container.add_widget(Widget(size_hint_y=None, height=dp(20)))

    def update_bg(self, instance, value):
        instance.rect.pos = instance.pos
        instance.rect.size = instance.size
        if hasattr(self, 'timeline_line'):
            self.timeline_line.points = [dp(40), 0, dp(40), instance.height]

    def show_error(self, message):
        error_box = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(100),
            padding=dp(20)
        )
        error_box.add_widget(Label(text="❌", font_size=dp(30)))
        error_box.add_widget(Label(text=message, font_size=dp(14), color=(0.8, 0.2, 0.2, 1)))
        self.ids.timeline_container.add_widget(error_box)

    def crear_actividad(self):
        print(f"[+] Ir a pantalla de agregar actividad para ciclo {self.ciclo_id}")
