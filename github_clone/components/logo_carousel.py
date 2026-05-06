import reflex as rx
from ..state.carousel_state import CarouselState

logos = [
    "/carrusel/ford.svg",
    "/carrusel/infosys.svg",
    "/carrusel/spotify.svg",
    "/carrusel/shopify.svg",
    "/carrusel/philips.svg",
    "/carrusel/societegenerale.svg",
    "/carrusel/vodafone.svg",
    "/carrusel/american-airlines.svg",
    "/carrusel/duolingo1.svg",
    "/carrusel/ey.svg",
    "/carrusel/mercadolibre1.svg",
    "/carrusel/mercedes-benz.svg",
]


def logo_item(logo_path):
    height = "40px"

    # 🔹 Ajustes específicos
    custom_filter = "grayscale(100%) brightness(1.2) opacity(0.7)"

    if "philips" in logo_path:
        height = "28px"

    elif "societegenerale" in logo_path:
        height = "55px"

    elif "ford" in logo_path:
        # 👈 MÁS VISIBLE
        custom_filter = "grayscale(100%) brightness(2.5) opacity(0.9)"
        hover_filter = "grayscale(0%) brightness(1.8) opacity(1)"

    elif "mercedes" in logo_path:
        # 👈 MÁS GRANDE + LIMPIO
        height = "55px"
        custom_filter = "grayscale(100%) brightness(1.5) opacity(0.9)"

    elif "vodafone" in logo_path:
        custom_filter = "grayscale(100%) brightness(3) opacity(1)"
        hover_filter = "grayscale(0%) brightness(1.6) opacity(1)" 
        
    return rx.image(
        src=logo_path,
        height=height,
        width="auto",
        object_fit="contain",
        filter=custom_filter,
        _hover={
            "filter": "grayscale(0%) brightness(1.4) opacity(1)",
            "transform": "scale(1.1)",
        },
        transition="all 0.3s ease",
    )


def logo_carousel():
    return rx.box(
        rx.hstack(
            rx.box(
                rx.hstack(
                    # 🔁 DUPLICACIÓN CLAVE (loop real)
                    *[logo_item(logo) for logo in logos + logos],

                    spacing="9",  # 👈 controla separación
                    align="center",

                    animation="marquee 28s linear infinite",
                    animation_play_state=rx.cond(
                        CarouselState.is_playing,
                        "running",
                        "paused"
                    ),
                    _hover={"animation_play_state": "paused"},

                    width="max-content",
                ),
                overflow="hidden",
                width="100%",
                padding_y="4em",
            ),

            # 🔘 BOTÓN PLAY/PAUSE
            rx.button(
                rx.icon(
                    tag=rx.cond(
                        CarouselState.is_playing,
                        "pause",
                        "play"
                    ),
                    size=22,
                    color="#7d8590"
                ),
                on_click=CarouselState.toggle_play,
                variant="ghost",
                z_index="20",
                margin_right="25px",
            ),

            width="100%",
            align="center",
            position="relative",
        ),

        width="100%",
        bg="#0d1117",
        position="relative",

        # 🔹 GRADIENTES LATERALES (fade)
        _before={
            "content": '""',
            "position": "absolute",
            "top": "0",
            "left": "0",
            "width": "120px",
            "height": "100%",
            "z_index": "2",
            "background": "linear-gradient(to right, #0d1117, transparent)"
        },
        _after={
            "content": '""',
            "position": "absolute",
            "top": "0",
            "right": "70px",
            "width": "120px",
            "height": "100%",
            "z_index": "2",
            "background": "linear-gradient(to left, #0d1117, transparent)"
        },

        # 🔥 ANIMACIÓN PERFECTA
        style={
            "@keyframes marquee": {
                "0%": {"transform": "translateX(0)"},
                "100%": {"transform": "translateX(-50%)"},
            }
        },
    )