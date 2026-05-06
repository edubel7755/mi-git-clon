import reflex as rx
from ..components.navbar import navbar
from ..components.hero import hero
from ..components.footer import footer
from ..components.section_tabs_video import section_tabs_video
from ..components.logo_carousel import logo_carousel
from ..components.accelerate_section import accelerate_section
from ..components.copilot_video_section import copilot_video_section
from ..components.features_duo import features_duo_section
from ..components.actions_section import actions_section
from ..components.security_section import security_section
from ..components.advanced_security import advanced_security_section
from ..components.security_pillars import security_pillars_section
from ..components.collaboration_section import collaboration_section
from ..components.planning_section import planning_section
from ..components.parallax_box import ParallaxBox
from ..state.parallax_state import ParallaxState
from ..components.startups_section import startups_section
from ..components.stories_section import stories_section
from ..components.footer_cta import footer_cta_section

def index():
    return ParallaxBox.create(
        rx.vstack(
            # 1. Navegación y Encabezado
            navbar(),
            hero(),

            # 3. Interfaz de Video y Tabs
            rx.box(
                section_tabs_video(),
                width="100%",
                bg="#0d1117",
                padding_top="20px",
                padding_bottom="80px",
            ),

            # 4. Carrusel de Logos
            logo_carousel(),

            # 5. Secciones principales
            accelerate_section(),
            copilot_video_section(),
            features_duo_section(),
            actions_section(),
            security_section(),
            advanced_security_section(),
            security_pillars_section(),
            collaboration_section(),
            planning_section(),
            startups_section(),
            stories_section(),
            footer_cta_section(),
            
            # 6. Pie de Página
            footer(),

            spacing="0",
        ),
        # ✅ Un solo listener para toda la página
        on_mouse_move=ParallaxState.on_mouse_move.throttle(50),  # type: ignore
        bg="#0d1117",
        width="100%",
    )