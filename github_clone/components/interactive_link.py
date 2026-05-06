import reflex as rx

def interactive_link(title: str, description: str, link_text: str, url: str = "#"):
    gh_blue = "#58a6ff"
    
    return rx.el.a(
        rx.box(
            rx.vstack(
                rx.heading(title, font_size="1.5em", color="white", font_weight="600"),
                rx.text(description, color="#7d8590", font_size="1em", line_height="1.5"),
                rx.hstack(
                    rx.text(
                        link_text,
                        font_weight="600",
                        color=gh_blue,
                        position="relative",
                        text_decoration="none",
                        transition="color 0.2s ease",
                        _after={
                            "content": '""',
                            "position": "absolute",
                            "width": "100%",
                            "height": "2px",
                            "bottom": "-2px",
                            "left": "0",
                            "background_color": gh_blue,
                            "transform": "scaleX(0)",
                            "transform_origin": "left",
                            "transition": "transform 0.3s ease-in-out",
                        },
                        _hover={
                            "cursor": "pointer",
                            "_after": {"transform": "scaleX(1)"},
                        },
                    ),
                    rx.icon(
                        tag="chevron_right",
                        size=18,
                        color=gh_blue,
                        transition="transform 0.2s ease",
                    ),
                    spacing="1",
                    align="center",
                    _hover={
                        "cursor": "pointer",
                        "& > svg": {"transform": "translateX(4px)"},
                    },
                ),
                align="start",
                spacing="3",
                padding="2.5em",
            ),
            border_top="1px solid #30363d",
            width="100%",
            transition="background 0.3s",
            _hover={"background": "rgba(255, 255, 255, 0.01)"},
        ),
        href=url,
        target="_blank",
        text_decoration="none",
        display="block",
        width="100%",
    )