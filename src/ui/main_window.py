"""Alarm manager main window."""
from __future__ import annotations
import tkinter as tk
from core.list_controller import ListController
from .control_panel import ControlPanel
from .list_panel import ListPanel
from .clock_panel import ClockPanel
from .theme import THEME

class MainWindow:
    """Alarm manager application."""
    def __init__(self) -> None:
        self.controller = ListController()
        self.root = tk.Tk()
        self.root.title("⏰ Gestor de Alarmas")
        self.root.geometry("1300x700")
        self.root.minsize(1300, 700)
        self.root.configure(bg=THEME.background)
        self._build_layout()
    
    def run(self) -> None:
        self.root.mainloop()
    
    def _build_layout(self) -> None:
        main = tk.Frame(self.root, bg=THEME.background)
        main.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        tk.Label(main, text="⏰ Gestor de Alarmas", bg=THEME.background, 
                fg=THEME.primary, font=("Segoe UI", 22, "bold")).pack(pady=(0, 20))
        
        content = tk.Frame(main, bg=THEME.background)
        content.pack(fill=tk.BOTH, expand=True)
        for i, size in enumerate([450, 450, 400]):
            content.columnconfigure(i, weight=1, minsize=size)
        content.rowconfigure(0, weight=1)
        
        self.clock_panel = ClockPanel(content, self.controller)
        self.control_panel = ControlPanel(content, self.controller, self._refresh_all, 
                                         lambda: setattr(self.clock_panel, 'current_alarm_index', 0),
                                         self.clock_panel)
        self.list_panel = ListPanel(content, self.controller, 
                                    lambda: setattr(self.clock_panel, 'current_alarm_index', 0))
        
        self.control_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        self.list_panel.grid(row=0, column=1, sticky="nsew", padx=(0, 10))
        self.clock_panel.grid(row=0, column=2, sticky="nsew")
        self._refresh_all()
    
    def _refresh_all(self) -> None:
        self.list_panel.update_display()
        self.clock_panel.update_display()
