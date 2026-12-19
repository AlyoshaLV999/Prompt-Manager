"""Monochrome vector icons rendered at @1x and @2x for HiDPI crispness."""

from __future__ import annotations

from collections.abc import Callable
from functools import lru_cache

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QIcon, QPainter, QPainterPath, QPen, QPixmap

_DrawFn = Callable[[QPainter, QColor, float], None]


def _setup_stroke(painter: QPainter, color: QColor, width: float = 1.5) -> None:
    pen = QPen(color, width, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
    painter.setPen(pen)
    painter.setBrush(Qt.BrushStyle.NoBrush)


def _draw_sidebar(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.4)
    p.drawRoundedRect(QRectF(2, 3, 12, 10), 2, 2)
    p.drawLine(QPointF(6, 3), QPointF(6, 13))
    p.drawLine(QPointF(3.5, 6), QPointF(4.6, 6))
    p.drawLine(QPointF(3.5, 8.2), QPointF(4.6, 8.2))


def _draw_pin(p: QPainter, c: QColor, _s: float, *, filled: bool = False) -> None:
    _setup_stroke(p, c, 1.35)
    if filled:
        p.setBrush(c)
    body = QPainterPath()
    body.moveTo(6, 2.5)
    body.lineTo(10, 2.5)
    body.lineTo(9.4, 6.8)
    body.lineTo(11.5, 8.8)
    body.lineTo(4.5, 8.8)
    body.lineTo(6.6, 6.8)
    body.closeSubpath()
    p.drawPath(body)
    p.setBrush(Qt.BrushStyle.NoBrush)
    p.drawLine(QPointF(8, 8.8), QPointF(8, 13.5))


def _draw_folder(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.4)
    path = QPainterPath()
    path.moveTo(2, 5.2)
    path.lineTo(2, 11.8)
    path.quadTo(2, 13, 3.2, 13)
    path.lineTo(12.8, 13)
    path.quadTo(14, 13, 14, 11.8)
    path.lineTo(14, 6.2)
    path.quadTo(14, 5, 12.8, 5)
    path.lineTo(8, 5)
    path.lineTo(6.5, 3.2)
    path.lineTo(3.2, 3.2)
    path.quadTo(2, 3.2, 2, 4.4)
    path.closeSubpath()
    p.drawPath(path)


def _draw_copy(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.35)
    p.drawRoundedRect(QRectF(5.5, 2.5, 7.5, 8.5), 1.6, 1.6)
    back = QPainterPath()
    back.moveTo(3.5, 5.5)
    back.lineTo(3.5, 12.2)
    back.quadTo(3.5, 13.5, 4.8, 13.5)
    back.lineTo(10.2, 13.5)
    p.drawPath(back)


def _draw_edit(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.4)
    path = QPainterPath()
    path.moveTo(10.6, 2.8)
    path.lineTo(13.2, 5.4)
    path.lineTo(6.2, 12.4)
    path.lineTo(2.8, 13.2)
    path.lineTo(3.6, 9.8)
    path.closeSubpath()
    p.drawPath(path)
    p.drawLine(QPointF(9.2, 4.2), QPointF(11.8, 6.8))


def _draw_trash(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.35)
    p.drawLine(QPointF(2.8, 4.5), QPointF(13.2, 4.5))
    p.drawLine(QPointF(6.2, 2.5), QPointF(9.8, 2.5))
    body = QPainterPath()
    body.moveTo(4.2, 4.5)
    body.lineTo(4.9, 12.5)
    body.quadTo(5, 13.5, 6, 13.5)
    body.lineTo(10, 13.5)
    body.quadTo(11, 13.5, 11.1, 12.5)
    body.lineTo(11.8, 4.5)
    p.drawPath(body)
    p.drawLine(QPointF(6.8, 7), QPointF(6.8, 11))
    p.drawLine(QPointF(9.2, 7), QPointF(9.2, 11))


def _draw_plus(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.7)
    p.drawLine(QPointF(8, 3), QPointF(8, 13))
    p.drawLine(QPointF(3, 8), QPointF(13, 8))


def _draw_chevron_right(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.65)
    p.drawLine(QPointF(6, 3.8), QPointF(10.2, 8))
    p.drawLine(QPointF(10.2, 8), QPointF(6, 12.2))


def _draw_chevron_down(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.65)
    p.drawLine(QPointF(3.8, 6), QPointF(8, 10.2))
    p.drawLine(QPointF(8, 10.2), QPointF(12.2, 6))


def _draw_arrow_up(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.55)
    p.drawLine(QPointF(8, 12.5), QPointF(8, 3.5))
    p.drawLine(QPointF(4.2, 7.2), QPointF(8, 3.5))
    p.drawLine(QPointF(11.8, 7.2), QPointF(8, 3.5))


def _draw_arrow_down(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.55)
    p.drawLine(QPointF(8, 3.5), QPointF(8, 12.5))
    p.drawLine(QPointF(4.2, 8.8), QPointF(8, 12.5))
    p.drawLine(QPointF(11.8, 8.8), QPointF(8, 12.5))


def _draw_close(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.6)
    p.drawLine(QPointF(4.2, 4.2), QPointF(11.8, 11.8))
    p.drawLine(QPointF(11.8, 4.2), QPointF(4.2, 11.8))


def _draw_settings(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.4)
    p.drawEllipse(QPointF(8, 8), 2.3, 2.3)
    p.drawEllipse(QPointF(8, 8), 5.2, 5.2)
    for pt_a, pt_b in (
        ((8, 1.5), (8, 2.8)),
        ((8, 13.2), (8, 14.5)),
        ((1.5, 8), (2.8, 8)),
        ((13.2, 8), (14.5, 8)),
    ):
        p.drawLine(QPointF(*pt_a), QPointF(*pt_b))


def _draw_agent(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.4)
    star = QPainterPath()
    star.moveTo(8, 2)
    star.quadTo(8, 7.2, 13.5, 8)
    star.quadTo(8, 8.8, 8, 14)
    star.quadTo(8, 8.8, 2.5, 8)
    star.quadTo(8, 7.2, 8, 2)
    star.closeSubpath()
    p.drawPath(star)


def _draw_note(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.4)
    p.drawRoundedRect(QRectF(3, 2.2, 10, 11.6), 1.8, 1.8)
    p.drawLine(QPointF(5.5, 6), QPointF(10.5, 6))
    p.drawLine(QPointF(5.5, 8.7), QPointF(10.5, 8.7))
    p.drawLine(QPointF(5.5, 11.2), QPointF(8.5, 11.2))


def _draw_paperclip(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.45)
    path = QPainterPath()
    path.moveTo(10.8, 5.2)
    path.lineTo(6.0, 10.0)
    path.quadTo(4.6, 11.4, 6.0, 12.8)
    path.quadTo(7.4, 14.2, 8.8, 12.8)
    path.lineTo(12.6, 9.0)
    path.quadTo(14.5, 7.1, 12.6, 5.2)
    path.quadTo(10.7, 3.3, 8.8, 5.2)
    path.lineTo(4.8, 9.2)
    p.drawPath(path)


def _draw_backup(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.4)
    p.drawRoundedRect(QRectF(2.5, 3, 11, 10), 1.8, 1.8)
    p.drawLine(QPointF(8, 5.5), QPointF(8, 10.4))
    p.drawLine(QPointF(5.8, 8.3), QPointF(8, 10.5))
    p.drawLine(QPointF(10.2, 8.3), QPointF(8, 10.5))


def _draw_restore(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.4)
    p.drawArc(QRectF(3, 3, 10, 10), 30 * 16, 260 * 16)
    p.drawLine(QPointF(3.2, 3.5), QPointF(3.2, 6.8))
    p.drawLine(QPointF(3.2, 6.8), QPointF(6.5, 6.8))


def _draw_unload(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.4)
    p.drawPolygon([QPointF(8, 3.5), QPointF(3.2, 9.2), QPointF(12.8, 9.2)])
    p.drawLine(QPointF(3.2, 12.2), QPointF(12.8, 12.2))


def _draw_refresh(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.45)
    p.drawArc(QRectF(2.8, 2.8, 10.4, 10.4), 45 * 16, 290 * 16)
    p.drawLine(QPointF(12.5, 2.8), QPointF(12.5, 6.3))
    p.drawLine(QPointF(9.1, 6.3), QPointF(12.5, 6.3))


def _draw_sliders(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.4)
    p.drawLine(QPointF(2.5, 5), QPointF(13.5, 5))
    p.drawLine(QPointF(2.5, 11), QPointF(13.5, 11))
    p.setBrush(c)
    p.drawEllipse(QPointF(6, 5), 1.6, 1.6)
    p.drawEllipse(QPointF(10, 11), 1.6, 1.6)


def _draw_keyboard(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.35)
    p.drawRoundedRect(QRectF(1.8, 4, 12.4, 8), 1.8, 1.8)
    for x in (4.5, 7, 9.5, 11.5):
        p.drawPoint(QPointF(x, 6.7))
    p.drawLine(QPointF(5, 9.5), QPointF(11, 9.5))


def _draw_warning(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.45)
    tri = QPainterPath()
    tri.moveTo(8, 2.5)
    tri.lineTo(13.8, 12.8)
    tri.lineTo(2.2, 12.8)
    tri.closeSubpath()
    p.drawPath(tri)
    p.drawLine(QPointF(8, 6.3), QPointF(8, 9.6))
    p.drawPoint(QPointF(8, 11.3))


def _draw_search(p: QPainter, c: QColor, _s: float) -> None:
    _setup_stroke(p, c, 1.45)
    p.drawEllipse(QPointF(7, 7), 4.2, 4.2)
    p.drawLine(QPointF(10.1, 10.1), QPointF(13.2, 13.2))


_GLYPHS: dict[str, _DrawFn] = {
    "sidebar": _draw_sidebar,
    "pin": lambda p, c, s: _draw_pin(p, c, s, filled=False),
    "pin_filled": lambda p, c, s: _draw_pin(p, c, s, filled=True),
    "folder": _draw_folder,
    "copy": _draw_copy,
    "edit": _draw_edit,
    "trash": _draw_trash,
    "plus": _draw_plus,
    "chevron_right": _draw_chevron_right,
    "chevron_down": _draw_chevron_down,
    "arrow_up": _draw_arrow_up,
    "arrow_down": _draw_arrow_down,
    "close": _draw_close,
    "settings": _draw_settings,
    "agent": _draw_agent,
    "sparkles": _draw_agent,
    "note": _draw_note,
    "paperclip": _draw_paperclip,
    "backup": _draw_backup,
    "restore": _draw_restore,
    "unload": _draw_unload,
    "refresh": _draw_refresh,
    "sliders": _draw_sliders,
    "keyboard": _draw_keyboard,
    "warning": _draw_warning,
    "search": _draw_search,
}


def _render_pixmap(draw: _DrawFn, color: QColor, size: int, scale: int) -> QPixmap:
    pixmap = QPixmap(size * scale, size * scale)
    pixmap.fill(Qt.GlobalColor.transparent)
    pixmap.setDevicePixelRatio(float(scale))
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.scale(size / 16.0, size / 16.0)
    draw(painter, color, float(size))
    painter.end()
    return pixmap


@lru_cache(maxsize=256)
def _cached_icon(name: str, color_hex: str, size: int) -> QIcon:
    draw = _GLYPHS.get(name)
    if draw is None:
        raise ValueError(f"Unknown icon name: {name}")
    color = QColor(color_hex)
    icon = QIcon()
    icon.addPixmap(_render_pixmap(draw, color, size, 1))
    icon.addPixmap(_render_pixmap(draw, color, size, 2))
    return icon


def create_icon(name: str, color: str | QColor, size: int = 16) -> QIcon:
    """Return a cached HiDPI monochrome vector icon."""

    if name not in _GLYPHS:
        raise ValueError(f"Unknown icon name: {name}")
    color_hex = color.name() if isinstance(color, QColor) else QColor(color).name()
    return _cached_icon(name, color_hex, size)
