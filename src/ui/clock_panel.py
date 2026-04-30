"""Clock panel for analog clock display."""
from __future__ import annotations
import tkinter as tk
from tkinter import messagebox
from typing import TYPE_CHECKING
from .components import Panel, StyledButton
from .clock_widget import AnalogClock
from .theme import CLOCK_STYLES

if TYPE_CHECKING:
    from core.list_controller import ListController

class ClockPanel(Panel):
    """Panel for clock display."""
    
    def __init__(self, parent: tk.Widget, controller: ListController):
        super().__init__(parent, title="🕐 Reloj Analógico")
        self.controller = controller
        self.current_alarm_index = 0
        self._build_ui()
    
    def _build_ui(self) -> None:
        self.clock = AnalogClock(self.content)
        self.clock.pack(pady=(0, 10))
        
        nav_frame = tk.Frame(self.content, bg=self["bg"])
        nav_frame.pack(fill=tk.X, pady=(0, 10))
        
        StyledButton(nav_frame, "◀ Anterior", self._navigate_previous,
                    "Alarma anterior").pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        StyledButton(nav_frame, "Siguiente ▶", self._navigate_next,
                    "Siguiente alarma").pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5, 0))
        
        StyledButton(self.content, "🎨 Cambiar Estilo", self._show_style_menu,
                    "Cambia el diseño del reloj").pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(self.content, text="📊 Estadísticas:", bg=self["bg"], fg="#2C2416",
                font=("Segoe UI", 11, "bold")).pack(anchor=tk.W, pady=(0, 8))
        
        self.stats_var = tk.StringVar(value=self._format_stats())
        tk.Label(self.content, textvariable=self.stats_var, bg="#FAF8F5", fg="#6B5D4F",
                font=("Segoe UI", 10), justify=tk.LEFT, anchor="w", padx=10, pady=10).pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(self.content, text="📖 Instrucciones:", bg=self["bg"], fg="#2C2416",
                font=("Segoe UI", 11, "bold")).pack(anchor=tk.W, pady=(0, 8))
        tk.Label(self.content, text="1. Clic en corona ⚙️ para activar\n"
                "2. Arrastra manecillas (exterior=minutos)\n"
                "3. Clic derecho: restaurar hora\n"
                "4. Usa ◀▶ para navegar", bg=self["bg"], fg="#6B5D4F",
                font=("Segoe UI", 9), justify=tk.LEFT, anchor="w").pack(anchor=tk.W)
    
    def _navigate_previous(self) -> None:
        alarms = self.controller.view_forward()
        if not alarms:
            return messagebox.showinfo("Información", "No hay alarmas")
        self.current_alarm_index = (self.current_alarm_index - 1) % len(alarms)
        messagebox.showinfo("Navegación", 
            f"⏰ Anterior: {alarms[self.current_alarm_index]}\n📍 {self.current_alarm_index + 1}/{len(alarms)}")
        self.update_display()
    
    def _navigate_next(self) -> None:
        alarms = self.controller.view_forward()
        if not alarms:
            return messagebox.showinfo("Información", "No hay alarmas")
        self.current_alarm_index = (self.current_alarm_index + 1) % len(alarms)
        messagebox.showinfo("Navegación", 
            f"⏰ Siguiente: {alarms[self.current_alarm_index]}\n📍 {self.current_alarm_index + 1}/{len(alarms)}")
        self.update_display()
    
    def _show_style_menu(self) -> None:
        menu = tk.Menu(self.winfo_toplevel(), tearoff=0)
        for key, style in CLOCK_STYLES.items():
            menu.add_command(label=style.name, command=lambda k=key: self.clock.set_style(k))
        menu.post(self.winfo_pointerx(), self.winfo_pointery())
    
    def _format_stats(self) -> str:
        alarms = self.controller.view_forward()
        if alarms and 0 <= self.current_alarm_index < len(alarms):
            alarm, position = alarms[self.current_alarm_index], f"{self.current_alarm_index + 1}/{len(alarms)}"
        else:
            alarm, position, self.current_alarm_index = "---", "0/0", 0
        return (f"Total: {self.controller.list_size}\n"
                f"Operaciones: {self.controller.operation_count}\n"
                f"Alarma actual: {alarm}\n"
                f"Posición: {position}")
    
    def update_display(self) -> None:
        self.stats_var.set(self._format_stats())
        alarms = self.controller.view_forward()
        current = alarms[self.current_alarm_index] if alarms and 0 <= self.current_alarm_index < len(alarms) else "---"
        if not alarms or self.current_alarm_index >= len(alarms):
            self.current_alarm_index = 0
        self.clock.set_metrics(len(alarms), self.controller.operation_count, current)
