"""Reusable UI components."""
from __future__ import annotations
import tkinter as tk
from typing import Callable, Optional

class ToolTip:
    """Tooltip widget."""
    def __init__(self, widget: tk.Widget, text: str):
        self.widget, self.text, self.tooltip = widget, text, None
        widget.bind("<Enter>", self.show)
        widget.bind("<Leave>", self.hide)
    
    def show(self, event=None) -> None:
        x, y = self.widget.winfo_rootx() + 25, self.widget.winfo_rooty() + 25
        self.tooltip = tk.Toplevel(self.widget)
        self.tooltip.wm_overrideredirect(True)
        self.tooltip.wm_geometry(f"+{x}+{y}")
        tk.Label(self.tooltip, text=self.text, background="#FFFACD", relief="solid",
                borderwidth=1, font=("Segoe UI", 9), padx=8, pady=4).pack()
    
    def hide(self, event=None) -> None:
        if self.tooltip:
            self.tooltip.destroy()
            self.tooltip = None

class PlaceholderEntry(tk.Entry):
    """Entry with placeholder text."""
    def __init__(self, parent: tk.Widget, placeholder: str = "", **kwargs):
        self.default_fg = kwargs.pop("fg", "#2C2416")
        super().__init__(parent, fg=self.default_fg, **kwargs)
        self.placeholder, self.placeholder_color, self.showing_placeholder = placeholder, "#CCCCCC", True
        self.bind("<FocusIn>", self._on_focus_in)
        self.bind("<FocusOut>", self._on_focus_out)
        self.bind("<Key>", self._on_key, add="+")
        self._show_placeholder()
    
    def _show_placeholder(self) -> None:
        self.showing_placeholder = True
        self.delete(0, tk.END)
        self.insert(0, self.placeholder)
        self.config(fg=self.placeholder_color, state="normal")
    
    def _on_focus_in(self, event=None) -> None:
        if self.showing_placeholder:
            self.delete(0, tk.END)
            self.config(fg=self.default_fg)
            self.showing_placeholder = False
    
    def _on_focus_out(self, event=None) -> None:
        content = super().get()
        if not content or content == self.placeholder:
            self._show_placeholder()
    
    def _on_key(self, event=None) -> None:
        if self.showing_placeholder and event.char:
            self.delete(0, tk.END)
            self.config(fg=self.default_fg)
            self.showing_placeholder = False
    
    def get(self) -> str:
        if self.showing_placeholder:
            return ""
        content = super().get()
        return "" if content == self.placeholder else content
    
    def delete(self, first, last=None) -> None:
        super().delete(first, last)
        if not super().get() and not self.showing_placeholder:
            self._show_placeholder()

class StyledButton(tk.Button):
    """Styled button."""
    def __init__(self, parent: tk.Widget, text: str, command: Callable, tooltip: str = "", **kwargs):
        style = {"font": ("Segoe UI", 10, "bold"), "bg": "#8B7355", "fg": "#FFFFFF", "relief": "flat",
                "padx": 15, "pady": 10, "cursor": "hand2", "activebackground": "#7A6449", "activeforeground": "#FFFFFF"}
        style.update(kwargs)
        super().__init__(parent, text=text, command=command, **style)
        if tooltip:
            ToolTip(self, tooltip)
        self.bind("<Enter>", lambda e: self.config(bg="#7A6449"))
        self.bind("<Leave>", lambda e: self.config(bg="#8B7355"))

class Panel(tk.Frame):
    """Base panel."""
    def __init__(self, parent: tk.Widget, title: str = "", **kwargs):
        style = {"bg": "#FFFFFF", "relief": "flat"}
        style.update(kwargs)
        super().__init__(parent, **style)
        self.content = tk.Frame(self, bg=self["bg"])
        self.content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        if title:
            tk.Label(self.content, text=title, bg=self["bg"], fg="#8B7355",
                    font=("Segoe UI", 14, "bold")).pack(anchor=tk.W, pady=(0, 15))
