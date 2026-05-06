import reflex as rx
from ..state.navbar_state import NavbarState
from .dropdown_platform import DROPDOWN_STYLES, item

def open_source_item(text, url):
    return rx.el.a(
        rx.el.span(text),
        href=url,
        target="_blank",
        style={
            "font-size": "14px",
            "font-weight": "500",
            "color": "#1f2328",
            "padding": "6px 0",
            "transition": "color 0.15s ease",
            "display": "block",
            "text-decoration": "none",
        },
        _hover={"color": "#0969da"},
    )

def dropdown_opensource():
    return rx.cond(
        NavbarState.active_menu == "opensource",
        rx.box(
            rx.el.style(DROPDOWN_STYLES),
            rx.vstack(
                rx.hstack(
                    rx.vstack(
                        rx.text(
                            "COMMUNITY",
                            font_size="11px",
                            font_weight="600",
                            color="#636c76",
                            letter_spacing="0.05em",
                            margin_bottom="12px",
                        ),
                        item(
                            "GitHub Sponsors", 
                            "Fund open source developers", 
                            "/navbaricon/gitsponsors_icon.svg", 
                            "https://github.com/sponsors"
                        ),
                        align="start",
                        width="280px",
                        spacing="1",
                    ),
                    
                    rx.vstack(
                        rx.text(
                            "PROGRAMS",
                            font_size="11px",
                            font_weight="600",
                            color="#636c76",
                            letter_spacing="0.05em",
                            margin_bottom="12px",
                        ),
                        open_source_item("Security Lab", "https://securitylab.github.com"),
                        open_source_item("Maintainer Community", "https://github.com/maintainers"),
                        open_source_item("Accelerator", "https://accelerator.github.com"),
                        open_source_item("GitHub Stars", "https://stars.github.com"),
                        open_source_item("Archive Program", "https://archiveprogram.github.com"),
                        align="start",
                        width="200px",
                        spacing="1",
                    ),
                    
                    rx.vstack(
                        rx.text(
                            "REPOSITORIES",
                            font_size="11px",
                            font_weight="600",
                            color="#636c76",
                            letter_spacing="0.05em",
                            margin_bottom="12px",
                        ),
                        open_source_item("Topics", "https://github.com/topics"),
                        open_source_item("Trending", "https://github.com/trending"),
                        open_source_item("Collections", "https://github.com/collections"),
                        align="start",
                        width="200px",
                        spacing="1",
                    ),
                    spacing="8",
                    width="100%",
                    align="start",
                ),
                
                rx.el.a(
                    rx.hstack(
                        rx.el.span("View all open source", font_weight="600"),
                        rx.icon(tag="arrow_right", size=16),
                        spacing="2",
                        align="center",
                    ),
                    href="https://github.com/explore",
                    target="_blank",
                    class_name="footer-link",
                    padding="16px 24px",
                    width="100%",
                    border_top="1px solid #d0d7de",
                    margin_top="20px",
                    color="#636c76",
                    _hover={"color": "#0969da"},
                ),
                spacing="0",
                width="100%",
            ),
            on_mouse_enter=NavbarState.set_menu("opensource"),
            on_mouse_leave=NavbarState.close_menu,
            position="absolute",
            top="45px",
            left="0",
            bg="white",
            border="1px solid #d0d7de",
            border_radius="12px",
            padding="24px 0 0 0",
            min_width="750px",
            z_index="100",
            box_shadow="0px 8px 24px rgba(140, 149, 159, 0.2)",
            _before={
                "content": '""',
                "position": "absolute",
                "top": "-25px",
                "left": "0",
                "right": "0",
                "height": "25px",
            },
        ),
    )