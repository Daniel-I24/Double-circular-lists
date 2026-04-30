"""Analog clock widget."""
from __future__ import annotations
import datetime as dt, math, tkinter as tk, time
from .theme import THEME, CLOCK_STYLES

class AnalogClock(tk.Canvas):
    """Analog clock with crown adjustment."""
    def __init__(self, parent: tk.Misc) -> None:
        super().__init__(parent, width=420, height=440, bg=THEME.surface, highlightthickness=0)
        self._cx, self._cy, self._radius = 210, 190, 160
        self._alarm_count, self._manual_time, self._dragging, self._crown_pulled = 0, None, None, False
        self._last_tick, self._display_time = time.perf_counter(), dt.datetime.now()
        self._style = CLOCK_STYLES["classic"]
        for event, handler in [("<ButtonPress-1>", self._on_press), ("<B1-Motion>", self._on_drag),
                               ("<ButtonRelease-1>", lambda e: setattr(self, '_dragging', None)),
                               ("<ButtonPress-3>", lambda e: (setattr(self, '_manual_time', None), 
                                                             setattr(self, '_crown_pulled', False)))]:
            self.bind(event, handler)
        self._draw_static()
        self._tick()
    
    def set_metrics(self, count: int, ops: int, current: str = "---") -> None:
        self._alarm_count = max(0, count)
    
    def set_style(self, key: str) -> None:
        if key in CLOCK_STYLES:
            self._style = CLOCK_STYLES[key]
            self.delete("all")
            self._draw_static()
    
    def _draw_static(self) -> None:
        s = self._style
        for i in range(3):
            self.create_oval(self._cx - self._radius - i*2, self._cy - self._radius - i*2,
                           self._cx + self._radius + i*2, self._cy + self._radius + i*2,
                           fill="", outline=self._adjust_color(s.border_color, 1.0 - i*0.1), width=2, tags="static")
        self.create_oval(self._cx - self._radius, self._cy - self._radius, self._cx + self._radius, 
                        self._cy + self._radius, fill=s.face_color, outline=s.border_color, width=3, tags="static")
        
        for i in range(60):
            angle = math.radians(i * 6 - 90)
            if i % 5 == 0:
                outer, inner, width = self._polar(self._radius - 10, angle), self._polar(self._radius - 25, angle), 3
            else:
                outer, inner, width = self._polar(self._radius - 10, angle), self._polar(self._radius - 18, angle), 1
            self.create_line(outer[0], outer[1], inner[0], inner[1], fill=s.mark_color, width=width, tags="static")
        
        for num, angle in [(12, 270), (3, 0), (6, 90), (9, 180)]:
            x, y = self._polar(self._radius - 55, math.radians(angle))
            self.create_text(x, y, text=str(num), fill=s.text_color, font=("Segoe UI", 22, "bold"), tags="static")
        
        cx, cy = self._cx + self._radius + 5, self._cy
        self.create_rectangle(cx, cy - 12, cx + 15, cy + 12, fill=s.border_color, outline="", tags=("static", "crown"))
        
        self.create_oval(self._cx - 85, self._cy - 25, self._cx - 35, self._cy + 25,
                        fill=s.face_color, outline=s.subdial_color, width=2, tags="static")
        self.create_text(self._cx - 60, self._cy + 35, text="SEG", fill=s.text_color, font=("Segoe UI", 8), tags="static")
        self.create_oval(self._cx + 35, self._cy - 25, self._cx + 85, self._cy + 25,
                        fill=s.face_color, outline=s.subdial_color, width=2, tags="static")
        self.create_text(self._cx + 60, self._cy + 35, text="ALARMAS", fill=s.text_color, font=("Segoe UI", 8), tags="static")
    
    def _tick(self) -> None:
        self.delete("dynamic")
        now, s = self._get_time(), self._style
        sec, min, hr = now.second + now.microsecond / 1_000_000, now.minute + (now.second + now.microsecond / 1_000_000) / 60, (now.hour % 12) + (now.minute + (now.second + now.microsecond / 1_000_000) / 60) / 60
        
        self._draw_hand(hr * 30 - 90, 65, 6, s.hour_hand_color)
        self._draw_hand(min * 6 - 90, 95, 4, s.minute_hand_color)
        self._draw_hand(sec * 6 - 90, 115, 2, s.second_hand_color)
        self.create_oval(self._cx - 8, self._cy - 8, self._cx + 8, self._cy + 8, fill=s.border_color, outline="", tags="dynamic")
        
        self._draw_subdial(self._cx - 60, self._cy, sec * 6 - 90, 18, str(now.second).zfill(2), s)
        self._draw_subdial(self._cx + 60, self._cy, (self._alarm_count % 60) * 6 - 90, 18, str(self._alarm_count), s)
        
        for y, text, size in [(370, now.strftime("%H:%M:%S"), 16), (395, now.strftime("%d/%m/%Y"), 11),
                             (420, "🔧 Ajuste Manual" if self._manual_time else "⚙️ Hora del Sistema", 9)]:
            self.create_text(self._cx, y, text=text, fill=s.text_color if y != 420 else "#6B5D4F",
                           font=("Segoe UI", size, "bold" if y == 370 else "italic" if y == 420 else ""), tags="dynamic")
        self.after(50, self._tick)
    
    def _draw_hand(self, angle: float, length: float, width: int, color: str) -> tuple[float, float]:
        rad = math.radians(angle)
        x, y = self._polar(length, rad)
        self.create_line(self._cx, self._cy, x, y, fill=color, width=width, capstyle=tk.ROUND, tags="dynamic")
        return x, y
    
    def _draw_subdial(self, cx: int, cy: int, angle: float, length: float, text: str, style) -> None:
        rad = math.radians(angle)
        x, y = cx + math.cos(rad) * length, cy + math.sin(rad) * length
        self.create_line(cx, cy, x, y, fill=style.subdial_color, width=2, tags="dynamic")
        self.create_text(cx, cy, text=text, fill=style.text_color, font=("Segoe UI", 10, "bold"), tags="dynamic")
    
    def _polar(self, r: float, angle: float) -> tuple[float, float]:
        return (self._cx + math.cos(angle) * r, self._cy + math.sin(angle) * r)
    
    def _get_time(self) -> dt.datetime:
        now, elapsed = time.perf_counter(), max(0.0, time.perf_counter() - self._last_tick)
        self._last_tick = now
        if self._manual_time is None:
            return dt.datetime.now()
        if self._dragging is None:
            self._manual_time += dt.timedelta(seconds=elapsed)
        return self._manual_time
    
    def _on_press(self, event: tk.Event) -> None:
        cx, cy = self._cx + self._radius + 5, self._cy
        if cx <= event.x <= cx + 15 and cy - 12 <= event.y <= cy + 12:
            self._crown_pulled = not self._crown_pulled
            if self._crown_pulled and self._manual_time is None:
                self._manual_time = self._display_time
            elif not self._crown_pulled:
                self._manual_time, self._dragging = None, None
            return
        if self._crown_pulled:
            dist = math.hypot(event.x - self._cx, event.y - self._cy)
            if dist <= self._radius:
                self._dragging = "minute" if dist > 60 else "hour"
    
    def _on_drag(self, event: tk.Event) -> None:
        if not self._dragging or not self._crown_pulled:
            return
        if self._manual_time is None:
            self._manual_time = self._display_time
        dx, dy = event.x - self._cx, event.y - self._cy
        if dx == 0 and dy == 0:
            return
        angle = (math.degrees(math.atan2(dy, dx)) + 90) % 360
        if self._dragging == "minute":
            self._manual_time = self._manual_time.replace(minute=int(angle / 6) % 60, second=0, microsecond=0)
        elif self._dragging == "hour":
            hour = int(angle / 30) % 12
            if self._manual_time.hour >= 12:
                hour += 12
            self._manual_time = self._manual_time.replace(hour=hour, second=0, microsecond=0)
    
    @staticmethod
    def _adjust_color(hex_color: str, factor: float) -> str:
        hex_color = hex_color.lstrip('#')
        r, g, b = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        return f'#{int(min(255, max(0, r * factor))):02x}{int(min(255, max(0, g * factor))):02x}{int(min(255, max(0, b * factor))):02x}'
