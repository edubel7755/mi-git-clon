import reflex as rx
from github_clone.components.parallax_box import make_parallax_transform

def accelerate_section():
    char_transform = make_parallax_transform(center_x=700, center_y=400, sensitivity=20)

    return rx.box(
        rx.vstack(
            rx.center(
                rx.image(
                    src="/copilot.png",
                    width=["130px", "160px", "180px"],
                    style={
                        "transform": char_transform,
                        "transition": "transform 0.15s ease-out",
                        "will_change": "transform",
                    },
                ),
                height="220px",
                width="100%",
            ),
            rx.vstack(
                rx.heading(
                    "Accelerate your entire workflow",
                    font_size=["32px", "44px", "56px"],
                    font_weight="800",
                    color="white",
                    text_align="center",
                    letter_spacing="-0.03em",
                    line_height="1.1",
                ),
                rx.text(
                    "From your first line of code to final deployment, GitHub provides AI and automation tools to help you build and ship better software faster.",
                    font_size=["14px", "16px", "18px"],
                    color="rgba(255,255,255,0.7)",
                    text_align="center",
                    max_width="750px",
                    line_height="1.6",
                ),
                spacing="4",
                align="center",
                width="100%",
            ),
            spacing="8",
            align="center",
            width="100%",
        ),
        width="100%",
        padding_y=["60px", "100px", "120px"],
        background_color="#0d1117",
        overflow="hidden",
    )