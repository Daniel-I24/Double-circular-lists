"""List panel for alarm display."""
from __future__ import annotations
import tkinter as tk
from tkinter import messagebox
from typing import TYPE_CHECKING
from .components import Panel, StyledButton

if TYPE_CHECKING:
    from core.list_controller import ListController

class ListPanel(Panel):
    """Panel for alarm list display."""
    
    def __init__(self, parent: tk.Widget, controller: ListController, reset_nav: callable):
        super().__init__(parent, title="📋 Lista de Alarmas")
        self.controller, self.reset_nav = controller, reset_nav
        self._build_ui()
    
    def _build_ui(self) -> None:
        btn_frame = tk.Frame(self.content, bg=self["bg"])
        btn_frame.pack(fill=tk.X, pady=(0, 10))
        
        StyledButton(btn_frame, "🗑️ Eliminar Primera", self._delete_first,
                    "Elimina la primera alarma").pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        StyledButton(btn_frame, "🗑️ Eliminar Última", self._delete_last,
                    "Elimina la última alarma").pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5, 0))
        
        list_frame = tk.Frame(self.content, bg=self["bg"])
        list_frame.pack(fill=tk.BOTH, expand=False, pady=(0, 15))
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.listbox = tk.Listbox(list_frame, font=("Consolas", 11), bg="#FDFCFA", fg="#2C2416",
                                  relief="solid", bd=1, selectbackground="#8B7355", selectforeground="#FFFFFF",
                                  yscrollcommand=scrollbar.set, height=8)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.listbox.yview)
        self.listbox.bind("<Double-Button-1>", self._on_select)
        self.listbox.bind("<Return>", self._on_select)
        
        tk.Label(self.content, text="🔄 Recorrido Circular:", bg=self["bg"], fg="#2C2416",
                font=("Segoe UI", 11, "bold")).pack(anchor=tk.W, pady=(0, 5))
        
        self.traversal_text = tk.Text(self.content, height=6, wrap=tk.WORD, bg="#FDFCFA", fg="#2C2416",
                                     relief="solid", bd=1, font=("Consolas", 10))
        self.traversal_text.pack(fill=tk.BOTH, expand=True)
    
    def _delete_first(self) -> None:
        if self.controller.list_size == 0:
            return messagebox.showwarning("Advertencia", "No hay alarmas")
        result = self.controller.delete_first()
        messagebox.showinfo("Resultado", f"{'✅' if result.success else '⚠️'} {result.message}")
        self.reset_nav()
        self.update_display()
    
    def _delete_last(self) -> None:
        if self.controller.list_size == 0:
            return messagebox.showwarning("Advertencia", "No hay alarmas")
        result = self.controller.delete_last()
        messagebox.showinfo("Resultado", f"{'✅' if result.success else '⚠️'} {result.message}")
        self.reset_nav()
        self.update_display()
    
    def _on_select(self, event=None) -> None:
        selection = self.listbox.curselection()
        if selection:
            alarms = self.controller.view_forward()
            if selection[0] < len(alarms):
                messagebox.showinfo("Alarma Seleccionada", f"⏰ {alarms[selection[0]]}")
    
    def update_display(self) -> None:
        alarms = self.controller.view_forward()
        self.listbox.delete(0, tk.END)
        
        if alarms:
            for i, alarm in enumerate(alarms, 1):
                self.listbox.insert(tk.END, f"  {i}. {alarm}")
            route = " → ".join(alarms) + f" → {alarms[0]}"
            text = f"Estructura circular:\n{route}\n\nEl último apunta al primero."
        else:
            self.listbox.insert(tk.END, "  Sin alarmas")
            text = "Sin alarmas\n\nAgrega tu primera alarma."
        
        self.traversal_text.configure(state=tk.NORMAL)
        self.traversal_text.delete("1.0", tk.END)
        self.traversal_text.insert(tk.END, text)
        self.traversal_text.configure(state=tk.DISABLED)
