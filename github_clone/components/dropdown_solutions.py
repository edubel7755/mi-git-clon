import reflex as rx
from ..state.navbar_state import NavbarState
# Importamos los estilos base pero aplicaremos una variante simple
from .dropdown_platform import DROPDOWN_STYLES 

def solution_item(text, url):
    """Crea un ítem de texto que brilla en azul al hacer hover, sin iconos extra"""
    return rx.el.a(
        rx.el.span(text),
        href=url,
        target="_blank",
        style={
            "font-size": "14px",
            "font-weight": "500",
            "color": "#1f2328",
            "padding": "6px 0",
            "transition": "color 0.15s ease",
            "display": "block",
            "text-decoration": "none",
        },
        _hover={"color": "#0969da"}, # El brillo azul de GitHub
    )

def dropdown_solutions():
    return rx.cond(
        NavbarState.active_menu == "solutions",
        rx.box(
            rx.el.style(DROPDOWN_STYLES),
            rx.vstack(
                rx.hstack(
                    # Columna 1: BY COMPANY SIZE
                    rx.vstack(
                        rx.text(
                            "BY COMPANY SIZE",
                            font_size="11px",
                            font_weight="600",
                            color="#636c76",
                            letter_spacing="0.05em",
                            margin_bottom="8px",
                        ),
                        solution_item("Enterprises", "https://github.com/enterprise"),
                        solution_item("Small and medium teams", "https://github.com/team"),
                        solution_item("Startups", "https://github.com/startups"),
                        solution_item("Nonprofits", "https://github.com/nonprofit"),
                        align="start",
                        width="200px",
                        spacing="1",
                    ),
                    # Columna 2: BY USE CASE
                    rx.vstack(
                        rx.text(
                            "BY USE CASE",
                            font_size="11px",
                            font_weight="600",
                            color="#636c76",
                            letter_spacing="0.05em",
                            margin_bottom="8px",
                        ),
                        solution_item("App Modernization", "https://github.com/solutions/modernization"),
                        solution_item("DevSecOps", "https://github.com/solutions/devsecops"),
                        solution_item("DevOps", "https://github.com/solutions/devops"),
                        solution_item("CI/CD", "https://github.com/solutions/ci-cd"),
                        solution_item("View all use cases →", "https://github.com/solutions"),
                        align="start",
                        width="200px",
                        spacing="1",
                    ),
                    # Columna 3: BY INDUSTRY
                    rx.vstack(
                        rx.text(
                            "BY INDUSTRY",
                            font_size="11px",
                            font_weight="600",
                            color="#636c76",
                            letter_spacing="0.05em",
                            margin_bottom="8px",
                        ),
                        solution_item("Healthcare", "https://github.com/solutions/industries/healthcare"),
                        solution_item("Financial services", "https://github.com/solutions/industries/financial-services"),
                        solution_item("Manufacturing", "https://github.com/solutions/industries/manufacturing"),
                        solution_item("Government", "https://github.com/solutions/industries/government"),
                        solution_item("View all industries →", "https://github.com/solutions"),
                        align="start",
                        width="200px",
                        spacing="1",
                    ),
                    spacing="8",
                    width="100%",
                    align="start",
                ),
                # Footer con el mismo estilo gris de Platform
                rx.el.a(
                    rx.el.span("View all solutions"),
                    rx.el.span("→"),
                    href="https://github.com/solutions",
                    target="_blank",
                    class_name="footer-link",
                    margin_top="10px",
                ),
                spacing="0",
                width="100%",
            ),
            # Eventos de persistencia
            on_mouse_enter=NavbarState.set_menu("solutions"),
            on_mouse_leave=NavbarState.close_menu,
            
            # Layout del contenedor
            position="absolute",
            top="45px",
            left="0",
            bg="white",
            border="1px solid #d0d7de",
            border_radius="12px",
            padding="24px 0 0 24px",
            min_width="740px",
            z_index="100",
            box_shadow="0px 8px 24px rgba(140, 149, 159, 0.2)",
            overflow="hidden",
            
            # Puente invisible para el mouse
            _before={
                "content": '""',
                "position": "absolute",
                "top": "-25px",
                "left": "0",
                "right": "0",
                "height": "25px",
            },
        ),
    )