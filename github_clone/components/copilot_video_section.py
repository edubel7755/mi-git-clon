import reflex as rx

def copilot_video_section():
    return rx.box(
        rx.center(
            rx.box(
                rx.video(
                    src="https://videos.ctfassets.net/8aevphvgewt8/490cvTcPE95XqUKGA4C2Kn/427a8803b029857c58167cce0e855191/github-copilot-agent-mode.mp4",
                    playing=True,
                    loop=True,
                    muted=True,
                    controls=False,
                    width="100%",
                    height="auto",
                    border_radius="16px",
                ),
                padding="1px",
                border_radius="18px",
                background="linear-gradient(180deg, rgba(151, 71, 255, 0.4) 0%, transparent 100%)",
                box_shadow="0 0 100px -30px rgba(151, 71, 255, 0.5)",
                width=["92%", "85%", "800px"],
                position="relative",
            ),
            width="100%",
            padding_y=["4em", "6em"],
            background="radial-gradient(circle at center, rgba(151, 71, 255, 0.1) 0%, transparent 70%)",
        ),
        width="100%",
        background_color="#0d1117",
        overflow="visible",
    )