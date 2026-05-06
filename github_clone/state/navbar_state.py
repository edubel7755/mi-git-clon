import reflex as rx
import asyncio

class NavbarState(rx.State):
    active_menu: str = ""
    is_open: bool = False  # Para el buscador
    _hover_task: int = 0 # Variable interna para controlar el tiempo

    @rx.event
    async def set_menu(self, menu: str):
        # Cancelamos cualquier intención previa de cerrar el menú
        self._hover_task += 1
        self.active_menu = menu

    @rx.event
    async def close_menu(self):
        # Guardamos el ID de esta tarea de cierre
        current_task = self._hover_task
        await asyncio.sleep(0.2)
        
        if current_task == self._hover_task:
            self.active_menu = ""

    @rx.event
    def toggle_search(self):
        self.is_open = not self.is_open