import reflex as rx
from github_clone.components.parallax_box import make_parallax_transform


def startups_section():
    char_transform = make_parallax_transform(center_x=700, center_y=400, sensitivity=18)

    return rx.center(
        rx.vstack(
            rx.image(
                src="/patito.png",
                width="80px",
                style={
                    "transform": char_transform,
                    "transition": "transform 0.15s ease-out",
                    "will_change": "transform",
                },
            ),
            rx.heading(
                rx.text.span("From startups to enterprises,", color="white"),
                rx.text.span(
                    " GitHub scales with teams of any size in any industry.",
                    color="#7d8590",
                ),
                font_size=["1.6em", "2.2em", "2.6em"],
                text_align="center",
                font_weight="700",
                line_height="1.3",
                max_width="700px",
            ),
            align="center",
            spacing="6",
        ),
        width="100%",
        padding_y="8em",
        background="#0d1117",
    )