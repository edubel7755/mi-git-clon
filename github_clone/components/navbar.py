import reflex as rx
from ..styles.colors import *
from ..state.navbar_state import NavbarState

# Importamos los dropdowns
from .dropdown_platform import dropdown_platform
from .dropdown_solutions import dropdown_solutions
from .dropdown_resources import dropdown_resources
from .dropdown_opensource import dropdown_opensource
from .dropdown_enterprise import dropdown_enterprise

# Importamos el modal del buscador
from .search_menu import search_modal 

def nav_item(text, key):
    """Representa cada botón de la navbar con su flecha"""
    return rx.hstack(
        rx.text(text, font_weight="400", font_size="15px", color="#ffffff"),
        rx.image(
            src="/navbaricon/flechaabajo_icon.svg", 
            width="10px",
            filter="brightness(0) invert(1)", 
            opacity="0.7"
        ),
        spacing="1",
        cursor="pointer",
        # Al entrar al texto, activamos el menú en el State
        on_mouse_enter=NavbarState.set_menu(key),
        align="center",
        # Padding vertical para cerrar la brecha con el dropdown
        padding_y="15px",
        # Permite que los hijos del dropdown detecten el hover
        role="group",
        _hover={"opacity": "0.7"}, 
    )

def navbar():
    return rx.box(
        rx.hstack(
            # Logo
            rx.link(
                rx.image(
                    src="https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png",
                    width="32px",
                    filter="invert(1)",
                ),
                href="https://github.com/",
                is_external=True,
                padding_y="10px",
            ),

            # Menú Principal
            rx.hstack(
                # Envolvemos cada ítem en un Box para manejar el Mouse Leave
                rx.box(
                    nav_item("Platform", "platform"),
                    dropdown_platform(),
                    on_mouse_leave=NavbarState.close_menu,
                    position="relative",
                ),
                rx.box(
                    nav_item("Solutions", "solutions"),
                    dropdown_solutions(),
                    on_mouse_leave=NavbarState.close_menu,
                    position="relative",
                ),
                rx.box(
                    nav_item("Resources", "resources"),
                    dropdown_resources(),
                    on_mouse_leave=NavbarState.close_menu,
                    position="relative",
                ),
                rx.box(
                    nav_item("Open Source", "opensource"),
                    dropdown_opensource(),
                    on_mouse_leave=NavbarState.close_menu,
                    position="relative",
                ),
                rx.box(
                    nav_item("Enterprise", "enterprise"),
                    dropdown_enterprise(),
                    on_mouse_leave=NavbarState.close_menu,
                    position="relative",
                ),
                rx.link(
                    rx.text("Pricing", font_weight="400", font_size="14px", color="#ffffff"),
                    href="https://github.com/pricing",
                    is_external=True,
                    text_decoration="none",
                    padding_y="15px",
                    _hover={"opacity": "0.7"},
                ),
                rx.link(
                    rx.text("EDUARDO", font_weight="400", font_size="14px", color="#ffffff"),
                    href="https://github.com/pricing",
                    is_external=True,
                    text_decoration="none",
                    padding_y="15px",
                    _hover={"opacity": "0.7"},
                ),
                
                spacing="4",
                align="center",
                margin_left="1em",
            ),

            rx.spacer(),

            # Disparador del buscador
            rx.hstack(
                rx.image(
                    src="/navbaricon/lupa_icon.svg", 
                    width="16px", 
                    margin_left="8px",
                    filter="brightness(0) invert(1)"
                ),
                rx.text(
                    "Search or jump to...", 
                    color="#7d8590", 
                    font_size="14px", 
                    flex="1",
                    padding_y="5px"
                ),
                rx.image(
                    src="/navbaricon/barrabusqueda_icon.svg", 
                    width="18px", 
                    margin_right="8px",
                    filter="brightness(0) invert(1)", 
                    opacity="0.5"
                ),
                bg="#161b22", 
                border=f"1px solid {BORDER}",
                border_radius="6px",
                align="center",
                spacing="2",
                height="30px",
                width="240px",
                cursor="pointer",
                on_click=NavbarState.toggle_search,
                _hover={"border_color": "#58a6ff"},
                transition="all 0.2s ease",
            ),

            # Auth Buttons
            rx.hstack(
                rx.link(
                    rx.text("Sign in", font_size="14px", color="white", white_space="nowrap"),
                    href="https://github.com/login",
                    is_external=True,
                    text_decoration="none",
                    _hover={"opacity": "0.7"},
                ),
                rx.link(
                    rx.button(
                        "Sign up",
                        variant="outline",
                        border="1px solid #ffffff",
                        color="white",
                        border_radius="6px",
                        background="transparent",
                        size="2",
                        cursor="pointer",
                        _hover={"opacity": "0.8", "bg": "rgba(255,255,255,0.1)"},
                    ),
                    href="https://github.com/signup",
                    is_external=True,
                    text_decoration="none",
                ),
                spacing="4",
                align="center",
            ),

            width="100%",
            padding="0px 32px", # Padding vertical 0 para que los nav_items controlen la altura
            bg=BG_MAIN,
            color=TEXT_MAIN,
            border_bottom=f"1px solid {BORDER}",
            align="center",
            spacing="4",
        ),
        
        # Modal del buscador
        search_modal(),
        
        width="100%",
        position="fixed",
        top="0",
        z_index="1000",
    )