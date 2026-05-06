import reflex as rx
from ..state.navbar_state import NavbarState
from .dropdown_platform import DROPDOWN_STYLES, item

def dropdown_enterprise():
    return rx.cond(
        NavbarState.active_menu == "enterprise",
        rx.box(
            rx.el.style(DROPDOWN_STYLES),
            rx.vstack(
                rx.hstack(
                    rx.vstack(
                        rx.text(
                            "ENTERPRISE SOLUTIONS",
                            font_size="11px",
                            font_weight="600",
                            color="#636c76",
                            letter_spacing="0.05em",
                            margin_bottom="12px",
                        ),
                        item(
                            "Enterprise platform", 
                            "AI-powered developer platform", 
                            "/navbaricon/enterpriseplatform_icon.svg", 
                            "https://github.com/enterprise"
                        ),
                        align="start",
                        width="320px",
                        spacing="1",
                    ),
                    
                    rx.vstack(
                        rx.text(
                            "AVAILABLE ADD-ONS",
                            font_size="11px",
                            font_weight="600",
                            color="#636c76",
                            letter_spacing="0.05em",
                            margin_bottom="12px",
                        ),
                        item(
                            "GitHub Advanced Security", 
                            "Enterprise-grade security", 
                            "/navbaricon/advancedsecurity_icon.svg", 
                            "https://github.com/features/security/software-supply-chain"
                        ),
                        item(
                            "Copilot for Business", 
                            "Enterprise AI features", 
                            "/navbaricon/gitcopilot_icon.svg", 
                            "https://github.com/features/copilot"
                        ),
                        item(
                            "Premium Support", 
                            "24/7 support", 
                            "/navbaricon/premiumsoport_icon.svg", 
                            "https://github.com/premium-support"
                        ),
                        align="start",
                        width="320px",
                        spacing="1",
                    ),
                    spacing="8",
                    width="100%",
                    align="start",
                ),
                
                rx.el.a(
                    rx.hstack(
                        rx.el.span("Contact sales", font_weight="600"),
                        rx.icon(tag="arrow_right", size=16),
                        spacing="2",
                        align="center",
                    ),
                    href="https://github.com/enterprise/contact",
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
            on_mouse_enter=NavbarState.set_menu("enterprise"),
            on_mouse_leave=NavbarState.close_menu,
            position="absolute",
            top="45px",
            left="0",
            bg="white",
            border="1px solid #d0d7de",
            border_radius="12px",
            padding="24px 0 0 0",
            min_width="720px",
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