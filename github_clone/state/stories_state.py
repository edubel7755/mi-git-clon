import reflex as rx

class StoriesState(rx.State):
    selected_tab: str = "industry"
    hovered_card: int = -1

    def set_tab(self, tab: str):
        self.selected_tab = tab

    def set_hovered(self, index: int):
        self.hovered_card = index