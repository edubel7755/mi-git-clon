from typing import Any
from dataclasses import dataclass
import reflex as rx
from reflex import el
from reflex_base.vars.base import Var, VarData
from reflex.utils.imports import ImportVar
from github_clone.state.parallax_state import ParallaxState


@dataclass
class MouseMoveEvent:
    clientX: float
    clientY: float


def mouse_move_signature(e: MouseMoveEvent):
    return [e.clientX, e.clientY]


class ParallaxBox(el.Div):
    """Solo usado en el root de la página para capturar el mouse."""
    def get_event_triggers(self) -> dict[str, Any]:
        return {
            **super().get_event_triggers(),
            "on_mouse_move": mouse_move_signature,
        }


def make_parallax_transform(
    center_x: float = 700,
    center_y: float = 400,
    sensitivity: float = 20,
) -> Var:
    raw_x = ParallaxState.mouse_x
    raw_y = ParallaxState.mouse_y

    tx = (raw_x - center_x) / sensitivity
    ty = (raw_y - center_y) / sensitivity
    tx_js = tx._js_expr  # type: ignore
    ty_js = ty._js_expr  # type: ignore
    js_var_name = raw_x._js_expr.split(".")[0]  # type: ignore

    var_data = VarData(
        state=ParallaxState.get_full_name(),
        field_name="mouse_x",
        imports={
            "$/utils/context": (ImportVar(tag="StateContexts"),),
            "react": (ImportVar(tag="useContext"),),
        },
        hooks={
            f"const {js_var_name} = useContext(StateContexts.{js_var_name})": None
        },
    )

    return Var(
        _js_expr=(
            f"`translate3d(${{{tx_js}}}px, ${{{ty_js}}}px, 0)"
            f" rotateX(${{-({ty_js})}}deg)"
            f" rotateY(${{{tx_js}}}deg)`"
        ),
        _var_type=str,
        _var_data=var_data,
    )