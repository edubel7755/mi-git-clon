import reflex as rx
from github_clone.state.stories_state import StoriesState


def tab_button(label: str, value: str):
    is_selected = StoriesState.selected_tab == value
    return rx.button(
        label,
        on_click=StoriesState.set_tab(value),  # type: ignore
        background=rx.cond(is_selected, "#161b22", "transparent"),
        color=rx.cond(is_selected, "white", "#7d8590"),
        border=rx.cond(is_selected, "1px solid #30363d", "1px solid transparent"),
        padding="0.5em 1.5em",
        border_radius="20px",
        font_weight="600",
        _hover={"color": "white"},
        cursor="pointer",
    )


def story_card(logo_url: str, industry: str, title: str, bg_image: str, card_index: int):
    is_hovered = StoriesState.hovered_card == card_index

    return rx.box(
        # Capa de fondo que se revela
        rx.box(
            position="absolute",
            top="0", left="0", right="0", bottom="0",
            background_image=f"url({bg_image})",
            background_size="cover",
            background_position="center",
            opacity=rx.cond(is_hovered, "0.4", "0"),
            transition="opacity 0.4s ease",
            z_index="0",
        ),

        # Contenido principal
        rx.vstack(
            rx.image(src=logo_url, height="40px", width="auto", margin_bottom="2em"),
            rx.spacer(),
            rx.vstack(
                rx.text(industry, color="#7d8590", font_size="0.9em", font_weight="500"),
                rx.heading(
                    title,
                    color="white",
                    font_size="1.4em",
                    font_weight="600",
                    line_height="1.3",
                ),
                rx.hstack(
                    rx.text("Read customer story", color="#58a6ff", font_size="0.9em", font_weight="600"),
                    rx.icon(tag="chevron_right", size=16, color="#58a6ff"),
                    spacing="1",
                    margin_top="1em",
                    opacity=rx.cond(is_hovered, "1", "0"),
                    transform=rx.cond(is_hovered, "translateX(0px)", "translateX(-10px)"),
                    transition="all 0.3s ease-in-out",
                ),
                align_items="start",
                spacing="2",
            ),
            height="100%",
            width="100%",
            align_items="start",
            padding="2.5em",
            position="relative",
            z_index="1",
        ),

        on_mouse_enter=StoriesState.set_hovered(card_index),  # type: ignore
        on_mouse_leave=StoriesState.set_hovered(-1),          # type: ignore

        height="400px",
        border_right="1px solid #30363d",
        _last={"border_right": "none"},
        position="relative",
        overflow="hidden",
        background=rx.cond(is_hovered, "rgba(255,255,255,0.02)", "transparent"),
        transition="background 0.3s ease",
        cursor="pointer",
    )


def stories_section():
    return rx.vstack(
        # Selector de pestañas
        rx.center(
            rx.hstack(
                tab_button("By industry", "industry"),
                tab_button("By size", "size"),
                tab_button("By use case", "use_case"),
                background="rgba(22, 27, 34, 0.5)",
                padding="4px",
                border_radius="24px",
                border="1px solid #30363d",
                margin_bottom="4em",
            ),
            width="100%",
        ),

        # Grid de tarjetas según pestaña activa
        rx.match(
            StoriesState.selected_tab,

            ("industry", rx.grid(
                story_card(
                    "/figma.png",
                    "Technology",
                    "Figma streamlines development and strengthens security",
                    "https://images.ctfassets.net/8aevphvgewt8/5m9WKL1QJeiDrnxuL9pBux/f7336610c32283d86c71235c0d54ee16/figma.webp",
                    0,
                ),
                story_card(
                    "/carrusel/mercedes-benz.svg",
                    "Automotive",
                    "Mercedes-Benz standardizes source code and automates onboarding",
                    "https://images.ctfassets.net/8aevphvgewt8/2so1SgbMPgAN2M091ep1YR/3c268f706e7a53fb79276b863e0c9436/mercedes-benz.webp",
                    1,
                ),
                story_card(
                    "/mercadolibre2.png",
                    "Financial services",
                    "Mercado Libre cuts coding time by 50%",
                    "https://images.ctfassets.net/8aevphvgewt8/6qeISSuZ9JWsaytftY1gqk/bd5f4532732d5cf163c8e1a2557f42ba/mercado-libre.webp",
                    2,
                ),
                grid_template_columns=["1fr", "1fr", "1fr 1fr 1fr"],
                width="100%",
                border_y="1px solid #30363d",
            )),

            ("size", rx.grid(
                story_card(
                    "/accenture.svg",
                    "Enterprises",
                    "Accenture customizes GitHub Copilot for its 12,000 developers",
                    "https://images.ctfassets.net/8aevphvgewt8/241lJPInJOBMu4KzlndiA9/3dda68c9e3dd72443040f9ec0f79fc43/accenture.webp",
                    0,
                ),
                story_card(
                    "/carrusel/philips.svg",
                    "Enterprises",
                    "Philips reduces infrastructure costs by 80%",
                    "https://images.ctfassets.net/8aevphvgewt8/1qobGuPOaHD5mEHWIMgwNw/843f29d5baefade0a6260928abb2222b/philips.webp",
                    1,
                ),
                story_card(
                    "/buffer.svg",
                    "Teams",
                    "Buffer enhances collaboration and control with GitHub Team",
                    "https://images.ctfassets.net/8aevphvgewt8/p9lE6W5qPklU0pkkLhxmN/33e6d0c652ad4507a99a9e2912875134/buffer.webp",
                    2,
                ),
                grid_template_columns=["1fr", "1fr", "1fr 1fr 1fr"],
                width="100%",
                border_y="1px solid #30363d",
            )),

            ("use_case", rx.grid(
                story_card(
                    "/telus.png",
                    "DevSecOps",
                    "TELUS saves $16.9M with GitHub",
                    "https://images.ctfassets.net/8aevphvgewt8/4cdBLmICq01lAhTsQg5EpI/5bb06a342377d0e59137562bb18b6a51/telus.webp",
                    0,
                ),
                story_card(
                    "/fullstory.svg",
                    "Automation",
                    "FullStory automates DevSecOps at scale with GitHub",
                    "https://images.ctfassets.net/8aevphvgewt8/1lHztvYLo6D7ulxPr61Bo8/d54d56e0a589aeb6e74e7552b0821ee2/fullstory.webp",
                    1,
                ),
                story_card(
                    "/ey.png",
                    "DevOps",
                    "EY leverages GitHub and Microsoft Azure DevOps to outpace competition",
                    "https://images.ctfassets.net/8aevphvgewt8/4BJucEyEzNF2UR18yq1zbJ/0abf11ba6d2574a2c62966683150f480/ey.webp",
                    2,
                ),
                grid_template_columns=["1fr", "1fr", "1fr 1fr 1fr"],
                width="100%",
                border_y="1px solid #30363d",
            )),
        ),

        width="100%",
        padding_y="6em",
        background="#0d1117",
    )