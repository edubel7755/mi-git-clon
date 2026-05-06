import reflex as rx

def custom_link_footer(text: str):
    """Reutiliza el efecto de subrayado animado y flecha."""
    gh_blue = "#58a6ff"
    return rx.link(
        rx.hstack(
            rx.text(
                text,
                font_weight="500",
                color=gh_blue,
                position="relative",
                _after={
                    "content": '""',
                    "position": "absolute",
                    "width": "100%",
                    "height": "2px",
                    "bottom": "-2px",
                    "left": "0",
                    "background_color": gh_blue,
                    "transform": "scaleX(0)",
                    "transform_origin": "left",
                    "transition": "transform 0.3s ease-in-out",
                },
                _hover={"_after": {"transform": "scaleX(1)"}},
            ),
            rx.icon(tag="chevron_right", size=18, color=gh_blue),
            spacing="1",
            align="center",
        ),
        href="#",
        _hover={"text_decoration": "none"},
    )

def footer_cta_section():
    return rx.vstack(
        # --- PARTE 1: Enlaces Superiores ---
        rx.center(
            rx.hstack(
                custom_link_footer("Explore customer stories"),
                rx.center(rx.box(width="1px", height="20px", background="#30363d")), # Divisor vertical
                custom_link_footer("View all solutions"),
                spacing="6",
                padding_y="4em",
            ),
            width="100%",
        ),

        # --- PARTE 2: Imagen de Personajes (Mona, etc.) ---
        rx.box(
            rx.image(
                src="/3ladoalado.jpeg",
                width="100%",
                max_width="1000px",
                height="auto",
            ),
           
        ),

        # --- PARTE 3: Texto y Formulario ---
        rx.vstack(
            rx.heading(
                "Millions of developers and businesses call GitHub home",
                color="white",
                font_size=["2em", "3em"],
                font_weight="700",
                text_align="center",
                max_width="800px",
                line_height="1.2",
            ),
            rx.text(
                "Whether you’re scaling your development process or just learning how to code, GitHub is where you belong. Join the world’s most widely adopted developer platform to build the technologies that shape what’s next.",
                color="#7d8590",
                font_size="1.2em",
                text_align="center",
                max_width="700px",
                margin_y="1.5em",
            ),
            
            # Formulario de Registro
            rx.hstack(
                rx.input(
                    placeholder="Enter your email",
                    padding="1.5em",
                    background="white",
                    border="none",
                    border_radius="6px 0 0 6px",
                    width=["100%", "300px"],
                    color="black",
                ),
                rx.button(
                    "Sign up for GitHub",
                    background="#1f883d",
                    color="white",
                    padding="1.5em 2em",
                    border_radius="0 6px 6px 0",
                    font_weight="bold",
                    _hover={"background": "#239a45"},
                ),
                rx.button(
                    "Try GitHub Copilot",
                    variant="outline",
                    padding="1.5em 2em",
                    border="1px solid #30363d",
                    color="white",
                    border_radius="6px",
                    font_weight="bold",
                    margin_left="1em",
                    _hover={"border_color": "#7d8590"},
                ),
                width="100%",
                justify="center",
                spacing="0", # Spacing 0 para que el input y el botón verde se peguen
                flex_wrap="wrap",
            ),

            # Pie de página pequeño
            rx.text(
                "1. GitHub internal customer data, 2025.",
                color="#7d8590",
                font_size="0.8em",
                margin_top="4em",
                align_self="start",
                padding_left=["2em", "4em"],
            ),

            align="center",
            width="100%",
            padding_y="6em",
            background="black",
        ),
        
        width="100%",
        background="black",
    )