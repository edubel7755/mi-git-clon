import reflex as rx
from ..state.video_state import VideoState

# 🎥 Mapeo de videos
videos = {
    "code": "https://github.githubassets.com/assets/code-1_desktop-6d44c7cb53b4aebb.mp4",
    "plan": "/plan.mp4",
    "collaborate": "https://github.githubassets.com/assets/collaborate_desktop-0ea8065884936245.mp4",
    "automate": "/automate.mp4",
    "secure": "/secure.mp4",
}

# 📝 Mapeo de textos descriptivos dinámicos
tab_texts = {
    "code": "Write, test, and fix code quickly with GitHub Copilot, from simple boilerplate to complex features.",
    "plan": "Align your team from idea to launch with tools that track work, visualize roadmaps, and gather insights.",
    "collaborate": "Enable your team to collaborate with agents to plan, code, and test the next big thing.",
    "automate": "Improve your software development process by automating builds, tests, and deployments with CI/CD.",
    "secure": "Leverage tooling to detect, review, and fix vulnerabilities before they reach production.",
}

def tab_button(label, key):
    """Componente para los botones de pestañas."""
    is_active = (VideoState.active_tab == key)
    return rx.box(
        rx.text(label, font_weight="500"),
        on_click=VideoState.set_tab(key),
        padding="10px 24px",
        border_radius="999px",
        cursor="pointer",
        transition="all 0.2s ease",
        bg=rx.cond(is_active, "#21262d", "transparent"),
        color=rx.cond(is_active, "white", "#7d8590"),
        border=rx.cond(is_active, "1px solid #30363d", "1px solid transparent"),
        _hover={"color": "white"}
    )

def section_tabs_video():
    """Sección principal que contiene el video, los botones y el texto dinámico."""
    return rx.box(
        rx.vstack(
            # 🎥 Contenedor del Monitor/Video
            rx.box(
                rx.video(
                    # El 'key' fuerza la recarga del video al cambiar de tab
                    key=f"video-{VideoState.active_tab}", 
                    src=rx.Var.create(videos)[VideoState.active_tab],
                    width="100%",
                    border_radius="12px",
                    auto_play=True,
                    loop=True,
                    muted=True,
                    plays_inline=True,
                    controls=True, # Mantenemos la estética limpia sin controles visibles
                ),
                width="100%",
                max_width="1000px",
                border="1px solid #30363d",
                border_radius="14px",
                overflow="hidden",
                bg="black",
                box_shadow="0 20px 50px rgba(0,0,0,0.5)", # Sombra para profundidad
            ),

            # 🔘 Fila de Botones (Tabs)
            rx.hstack(
                tab_button("Code", "code"),
                tab_button("Plan", "plan"),
                tab_button("Collaborate", "collaborate"),
                tab_button("Automate", "automate"),
                tab_button("Secure", "secure"),
                spacing="2",
                padding="6px",
                border_radius="999px",
                border="1px solid #30363d",
                bg="rgba(13, 17, 23, 0.8)",
                backdrop_filter="blur(10px)", # Efecto de desenfoque moderno
            ),

            # 📝 Texto Descriptivo Dinámico
            rx.text(
                rx.Var.create(tab_texts)[VideoState.active_tab],
                color="#7d8590",
                font_size="1.2em",
                text_align="center",
                max_width="700px",
                margin_top="1em",
                transition="opacity 0.3s ease", # Transición suave al cambiar
            ),

            spacing="6",
            align="center",
        ),
        width="100%",
        display="flex",
        justify_content="center",
        bg="#0d1117", 
        padding_y="80px", # Espaciado vertical balanceado
    )