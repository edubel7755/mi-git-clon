import reflex as rx

def security_section():
    """
    Componente para la sección centrado de seguridad de la aplicación.
    Presenta un icono de escudo, texto centrado y un efecto de aura púrpura inferior.
    """
    return rx.box(
        rx.center(
            rx.vstack(
                # 🛡️ Icono de Escudo de Seguridad
                # Usamos un Box con un degradado y sombra para imitar el icono 3D
                rx.box(
                    rx.icon(
                        tag="shield_check",
                        size=40,
                        color="white",
                    ),
                    display="flex",
                    align_items="center",
                    justify_content="center",
                    width="80px",
                    height="80px",
                    border_radius="24px",
                    # Degradado azul/morado similar al icono original
                    background="linear-gradient(135deg, #3fb950 0%, #2f81f7 50%, #7928ca 100%)",
                    box_shadow="0 0 40px rgba(47, 129, 247, 0.5)", # Resplandor azul
                    margin_bottom="2em",
                ),

                # Título Principal (Heading) centrado
                rx.heading(
                    "Built-in application security",
                    rx.el.br(),
                    "where found means fixed",
                    font_size=["2em", "2.5em", "3em"], # Responsive
                    color="white",
                    font_weight="800",
                    text_align="center",
                    line_height="1.2",
                    margin_bottom="0.5em",
                    letter_spacing="-0.02em",
                ),

                # Subtítulo/Descripción centrado
                rx.text(
                    "Use AI to find and fix vulnerabilities so your team can ship",
                    rx.el.br(),
                    "more secure software faster.",
                    color="#7d8590", # Gris de GitHub
                    font_size=["1.1em", "1.2em"],
                    text_align="center",
                    max_width="650px", # Limita el ancho para mejor legibilidad
                    line_height="1.6",
                ),
                
                align="center", # Centra el vstack horizontalmente
                spacing="0",
                width="100%",
                padding_y="6em", # Espaciado vertical interno
            ),
            width="100%",
        ),
        
        # 🟣 Efecto de Aura/Resplandor Púrpura Inferior
        position="relative",
        _after={
            "content": '""',
            "position": "absolute",
            "bottom": "0",
            "left": "50%",
            "transform": "translateX(-50%)",
            "width": "100%",
            "height": "60%", # Ocupa la mitad inferior
            # Degradado radial que se desvanece hacia arriba y los lados
            "background": "radial-gradient(ellipse at bottom, rgba(121, 40, 202, 0.15) 0%, rgba(13, 17, 23, 0) 70%)",
            "z_index": "-1", # Por detrás del texto
        },
        
        width="100%",
        background="#0d1117", # Fondo negro oscuro de GitHub
        overflow="hidden", # Corta el degradado si se sale
    )