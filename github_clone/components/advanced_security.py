import reflex as rx

def advanced_security_section():
    gh_blue = "#58a6ff"
    
    return rx.box(
        rx.box(
            rx.vstack(
                rx.heading(
                    rx.el.span("Apply fixes in seconds. ", color="white"),
                    rx.el.span(
                        "Spend less time debugging and more time building features with Copilot Autofix.",
                        color="#7d8590"
                    ),
                    font_size=["1.8em", "2.2em", "2.6em"],
                    font_weight="800",
                    line_height="1.2",
                    margin_bottom="1em",
                    letter_spacing="-0.02em",
                ),
                rx.el.a(
                    rx.hstack(
                        rx.text(
                            "Explore GitHub Advanced Security",
                            font_weight="600",
                            color=gh_blue,
                            position="relative",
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
                        rx.icon(
                            tag="chevron_right",
                            size=18,
                            color=gh_blue,
                        ),
                        spacing="1",
                        align="center",
                        _hover={"& > svg": {"transform": "translateX(4px)"}},
                    ),
                    href="https://github.com/security/advanced-security",
                    target="_blank",
                    text_decoration="none",
                ),
                width="100%",
                align="start",
                padding=["1.5em", "2em", "4em"],
            ),
            rx.center(
                rx.image(
                    src="https://images.ctfassets.net/8aevphvgewt8/5mzhSO4avmXBwkFsMzgXkW/91991e6258f14f54d23840b6c13c3013/hero-64ecd484397f.webp",
                    width="100%",
                    max_width="600px",
                    border_radius="12px",
                    box_shadow="0 0 80px -20px rgba(151, 71, 255, 0.3)",
                    transition="all 0.4s ease",
                ),
                width="100%",
                height="100%",
                min_height=["400px", "500px"],
                padding=["1em", "2em", "4em"],
                background="radial-gradient(circle at center, #161b22 0%, #0d1117 100%)",
            ),
            display="grid",
            grid_template_columns=["1fr", "1fr", "1fr 1fr"],
            width="100%",
            border_top="1px solid #30363d",
            align_items="center",
        ),
        width="100%",
        background="#0d1117",
    )