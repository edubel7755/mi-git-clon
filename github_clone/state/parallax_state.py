import reflex as rx

class ParallaxState(rx.State):
    mouse_x: float = 0
    mouse_y: float = 0

    @rx.event
    def on_mouse_move(self, x: float, y: float):
        self.mouse_x = x
        self.mouse_y = y