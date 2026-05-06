import reflex as rx
from .interactive_link import interactive_link

def features_duo_section():
    gh_blue = "#58a6ff"

    return rx.box(
        rx.grid(
            rx.vstack(
                rx.heading(
                    "Your AI partner everywhere.", 
                    font_size=["1.8em", "2.2em", "2.6em"], 
                    font_weight="800",
                    color="white",
                    letter_spacing="-0.02em"
                ),
                rx.text(
                    "Copilot is ready to work with you at each step of the software development lifecycle.",
                    color="rgba(255,255,255,0.7)", 
                    font_size="1.1em",
                    line_height="1.5",
                    margin_top="0.5em"
                ),
                rx.el.a(
                    rx.hstack(
                        rx.text(
                            "Explore GitHub Copilot",
                            font_weight="600",
                            position="relative",
                            color=gh_blue,
                            _after={
                                "content": '""',
                                "position": "absolute",
                                "width": "100%",
                                "height": "2px",
                                "bottom": "-2px",
                                "left": "0",
                                "background_color": gh_blue,
                                "transform": "scaleX(0)",
                                "transition": "transform 0.3s ease",
                            },
                            _hover={"_after": {"transform": "scaleX(1)"}},
                        ),
                        rx.icon(tag="arrow_right", size=20, color=gh_blue),
                        spacing="2",
                        align="center",
                        _hover={"& > svg": {"transform": "translateX(5px)"}},
                        transition="all 0.2s",
                    ),
                    href="https://github.com/features/copilot",
                    target="_blank",
                    text_decoration="none",
                    margin_top="2em",
                ),
                padding=["2em 1.5em", "4em 3em"],
                align="start",
                justify="center",
            ),
            rx.vstack(
                interactive_link(
                    "Duolingo",
                    "Duolingo boosts developer speed by 25% with GitHub Copilot.",
                    "Read customer story",
                    url="https://github.com/customer-stories/duolingo",
                ),
                interactive_link(
                    "Gartner",
                    "2025 Gartner® Magic Quadrant™ for AI Code Assistants.",
                    "Read industry report",
                    url="https://www.gartner.com/doc/reprints?id=1-2LVTG7RP&ct=250915&st=sb",
                ),
                spacing="0",
                width="100%",
                border_left=["none", "none", "1px solid #30363d"],
            ),
            grid_template_columns=["1fr", "1fr", "1fr 1fr"],
            width="100%",
            border_bottom="1px solid #30363d",
        ),
        width="100%",
        background="#0d1117",
    )