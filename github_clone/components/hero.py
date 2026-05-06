import reflex as rx
from ..styles.colors import *

def hero():
    return rx.box(
        rx.vstack(
            # --- SECCIÓN DE TEXTO ---
            rx.vstack(
                rx.text(
                    "The future of building",
                    font_size=["32px", "44px", "56px"],
                    font_weight="800",
                    text_align="center",
                    line_height="1.1",
                    color="white",
                    letter_spacing="-0.03em",
                ),
                rx.text(
                    "happens together",
                    font_size=["32px", "44px", "56px"],
                    font_weight="800",
                    text_align="center",
                    line_height="1.1",
                    color="white",
                    letter_spacing="-0.03em",
                ),
                rx.text(
                    "Tools and trends evolve, but collaboration endures. With GitHub, developers, agents, and code come together on one platform.",
                    font_size=["14px", "16px", "18px"],
                    color="rgba(255,255,255,0.8)",
                    text_align="center",
                    max_width="600px",
                    margin_top="1.2em",
                    line_height="1.6",
                ),
                align="center",
                width="100%",
                spacing="0",
            ),

            # --- SECCIÓN DE INPUT + BOTONES ---
            # Este hstack principal contiene los 3 bloques de la fila
            rx.hstack(
                # Bloque 1: Input + Sign Up (Pegados con spacing="0")
                rx.hstack(
                    rx.input(
                        placeholder="Enter your email",
                        width=["100%", "260px", "320px"],
                        height="48px",
                        border="none",
                        bg="white",
                        style={
                            "color": "#0d1117",
                            "font-weight": "500",
                            "border-radius": "6px 0 0 6px",
                            "&::placeholder": {
                                "color": "#000000 !important",
                                "opacity": "0.6 !important",
                            },
                        },
                        focus_border_color="transparent",
                        padding_left="1em",
                        font_size="14px",
                    ),
                    rx.el.a(
                        rx.button(
                            "Sign up for GitHub",
                            bg="#2da44e",
                            color="white",
                            height="48px",
                            padding="0 20px",
                            border_radius="0 6px 6px 0",
                            font_weight="600",
                            font_size="14px",
                            cursor="pointer",
                            _hover={"bg": "#2c974b"},
                        ),
                        href="https://github.com/signup",
                    ),
                    spacing="0",
                ),

                rx.el.a(
                    rx.button(
                        "EDUARDO",
                        variant="surface",
                        height="48px",
                        padding="0 20px",
                        border_radius="6px",
                        border="1px solid rgba(255,255,255,0.4)",
                        color="white",
                        font_weight="600",
                        font_size="14px",
                        bg="transparent",
                        cursor="pointer",
                        _hover={
                            "bg": "rgba(255,255,255,0.1)", 
                            "border_color": "rgba(255,255,255,0.7)"
                        },
                    ),
                    href="#",
                ),

                # Bloque 3: Botón de Copilot
                rx.el.a(
                    rx.button(
                        "Try GitHub Copilot",
                        variant="surface",
                        height="48px",
                        padding="0 20px",
                        border_radius="6px",
                        border="1px solid rgba(255,255,255,0.4)",
                        color="white",
                        font_weight="600",
                        font_size="14px",
                        bg="transparent",
                        cursor="pointer",
                        _hover={
                            "bg": "rgba(255,255,255,0.1)", 
                            "border_color": "rgba(255,255,255,0.7)"
                        },
                    ),
                    href="https://github.com/features/copilot",
                ),
                
                # Configuración de la fila completa
                spacing="4", # Espacio entre los 3 bloques anteriores
                justify="center",
                align_items="center",
                flex_wrap="wrap",
                margin_top="2.5em",
                width="100%",
            ),

            # --- IMAGEN DE PERSONAJES ---
            rx.box(
                rx.image(
                    src="/3enEstrellas2.png",
                    width=["100%", "80%", "700px"],
                    height="auto",
                    style={"mix-blend-mode": "normal"},
                    mask_image="linear-gradient(to bottom, transparent 0%, black 10%, black 80%, transparent 100%)",
                ),
                width="100%",
                display="flex",
                justify_content="center",
                margin_top="3em",
            ),

            spacing="0",
            align="center",
            width="100%",
            padding_top="6em",
        ),

        width="100%",
        min_height="100vh",
        overflow="hidden",
        style={
            "background": "linear-gradient(180deg, #1a1f6e 0%, #2d1b69 30%, #0d1117 70%)",
        },
    )