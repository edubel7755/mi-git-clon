import reflex as rx

class VideoState(rx.State):
    active_tab: str = "code"

    @rx.event
    def set_tab(self, tab: str):
        self.active_tab = tab