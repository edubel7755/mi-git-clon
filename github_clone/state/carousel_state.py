import reflex as rx
# En un archivo nuevo o en el mismo componente
class CarouselState(rx.State):
    is_playing: bool = True
    
    @rx.event
    def toggle_play(self):
        self.is_playing = not self.is_playing