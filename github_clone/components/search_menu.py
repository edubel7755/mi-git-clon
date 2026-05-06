import reflex as rx
from ..state.navbar_state import NavbarState 

def search_item(icon_path, title, url):
    return rx.link(
        rx.hstack(
            rx.image(
                src=icon_path, 
                width="18px", 
                height="18px",
                # Filtro para asegurar que el icono sea oscuro sobre el fondo blanco
                filter="brightness(0) opacity(0.8)", 
            ), 
            rx.text(title, color="#1f2328", font_size="14px", flex="1"),
            rx.text("Learn More", color="#636c76", font_size="12px"),
            spacing="3",
            padding="8px 16px",
            _hover={"bg": "#f6f8fa", "border_radius": "6px"},
            align="center",
            width="100%",
        ),
        href=url,
        is_external=True,
        text_decoration="none",
        width="100%",
    )

def search_modal():
    return rx.box(
        # Fondo oscuro (Overlay)
        rx.box(
            on_click=NavbarState.toggle_search,
            position="fixed",
            top="0",
            left="0",
            width="100vw",
            height="100vh",
            bg="rgba(31, 35, 40, 0.5)",
            z_index="1100",
        ),
        # El Modal Ancho
        rx.vstack(
            # Input de búsqueda estilo GitHub
            rx.box(
                rx.hstack(
                    rx.image(src="/navbaricon/lupa_icon.svg", width="16px", opacity="0.6", filter="brightness(0)"),
                    rx.input(
                        placeholder="Search or jump to...", 
                        variant="surface", 
                        width="100%", 
                        color="black",
                        bg="transparent",
                        border="none",
                        _focus={"outline": "none", "border": "none"},
                    ),
                    width="100%",
                    align="center",
                    spacing="2",
                    padding="4px 12px",
                    border="1px solid #d0d7de",
                    border_radius="6px",
                ),
                width="100%",
                padding="16px",
                border_bottom="1px solid #d0d7de",
            ),
            # Cuerpo: Resultados/Explorar
            rx.vstack(
                rx.text(
                    "Explore", 
                    color="#636c76", 
                    font_size="12px", 
                    font_weight="600", 
                    padding_left="16px",
                    margin_top="8px"
                ),
                search_item("/navbaricon/enterprise_search.svg", "Enterprise", "https://github.com/enterprise"),
                search_item("/navbaricon/advancedsecurity_icon.svg", "Security", "https://github.com/security"),
                search_item("/navbaricon/gitcopilot_icon.svg", "Copilot", "https://github.com/features/copilot"),
                search_item("/navbaricon/pricing.svg", "Pricing", "https://github.com/pricing"),
                spacing="0",
                width="100%",
                padding_x="8px",
                padding_bottom="12px",
            ),
            # Footer del modal
            rx.box(
                rx.link(
                    "Search syntax tips", 
                    href="https://docs.github.com/search-github/github-code-search/understanding-github-code-search-syntax", 
                    color="#0969da", 
                    font_size="12px",
                    is_external=True,
                    padding_left="16px",
                    _hover={"text_decoration": "underline"}
                ),
                padding_y="12px",
                border_top="1px solid #d0d7de",
                width="100%",
                bg="#f6f8fa",
            ),
            bg="white",
            width="90%",
            max_width="800px", # El ancho que buscabas
            border_radius="12px",
            position="fixed",
            top="80px",
            left="50%",
            transform="translateX(-50%)",
            z_index="1200",
            box_shadow="0px 8px 24px rgba(140, 149, 159, 0.2)",
            # Evita que el contenido se salga de los bordes redondeados
            overflow="hidden", 
        ),
        # Control de visibilidad
        display=rx.cond(NavbarState.is_open, "block", "none"),
    )