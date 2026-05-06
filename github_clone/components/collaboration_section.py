import reflex as rx
from github_clone.components.parallax_box import make_parallax_transform

def stat_card(value: str, description: str, link_text: str):
    return rx.vstack(
        rx.heading(value, color="white", font_size=["1.8em", "2.2em"], font_weight="800", letter_spacing="-0.02em"),
        rx.text(
            description,
            rx.el.span(
                f" {link_text}",
                color="#58a6ff",
                _hover={"text_decoration": "underline", "cursor": "pointer"},
            ),
            color="#7d8590",
            font_size="1em",
            text_align="center",
            line_height="1.5",
        ),
        align="center",
        padding=["2em", "3em"],
        width="100%",
        border_right=["none", "none", "1px solid #30363d"],
        _last={"border_right": "none"},
    )

def collaboration_section():
    char_transform = make_parallax_transform(center_x=750, center_y=400, sensitivity=25)

    return rx.box(
        rx.center(
            rx.grid(
                stat_card("70% MTTR reduction", "with Copilot Autofix", "1"),
                stat_card("8.3M secret leaks stopped", "in the past 12 months with push protection", "1"),
                grid_template_columns=["1fr", "1fr 1fr"],
                width="100%",
                max_width="1200px",
                border_bottom="1px solid #30363d",
            ),
            width="100%",
        ),

        rx.box(
            rx.vstack(
                rx.box(
                    rx.image(
                        src="/gatito.png",
                        width="110px",
                        style={
                            "transform": char_transform,
                            "transition": "transform 0.15s ease-out",
                            "filter": "drop-shadow(0 0 30px rgba(163, 113, 247, 0.35))",
                        },
                    ),
                    margin_bottom="1.5em",
                ),
                rx.vstack(
                    rx.heading(
                        "Work together, achieve more",
                        font_size=["32px", "44px", "56px"],
                        color="white",
                        text_align="center",
                        font_weight="800",
                        letter_spacing="-0.03em",
                        line_height="1.1",
                    ),
                    rx.text(
                        "From planning and discussion to code review, GitHub keeps your team's conversation and context next to your code.",
                        color="rgba(255,255,255,0.7)",
                        text_align="center",
                        max_width="650px",
                        font_size=["1em", "1.15em"],
                        line_height="1.6",
                    ),
                    align="center",
                    spacing="4",
                    width="100%",
                ),
                align="center",
                width="100%",
                padding_top=["4em", "6em"],
                padding_bottom=["3em", "5em"],
            ),
            width="100%",
        ),

        rx.center(
            rx.box(
                rx.box(
                    rx.image(
                        src="https://images.ctfassets.net/8aevphvgewt8/3ip0mnsbUMonRTsbnnIkOh/a940b7a975a801c8829c113d9799873d/hero-961322485af6.webp",
                        width="100%",
                        height="auto",
                        border_radius="12px",
                    ),
                    padding=["0.4em", "1.2em"],
                    background="rgba(22, 27, 34, 0.4)",
                    border="1px solid #30363d",
                    border_radius="24px",
                    box_shadow="0 0 120px -40px rgba(163, 113, 247, 0.25)",
                ),
                width="92%",
                max_width="1200px",
                padding_bottom=["5em", "10em"],
            ),
            width="100%",
        ),
        width="100%",
        background="#0d1117",
        overflow="hidden",
    )