"""Control panel for alarm management."""
from __future__ import annotations
import re, tkinter as tk
from tkinter import messagebox
from typing import TYPE_CHECKING
from .components import Panel, PlaceholderEntry, StyledButton

if TYPE_CHECKING:
    from core.list_controller import ListController

class ControlPanel(Panel):
    """Panel for alarm controls."""
    
    def __init__(self, parent: tk.Widget, controller: ListController, on_update: callable, reset_nav: callable, clock_panel=None):
        super().__init__(parent, title="⏰ Control de Alarmas")
        self.controller, self.on_update, self.reset_nav, self.clock_panel = controller, on_update, reset_nav, clock_panel
        self._build_ui()
    
    def _build_ui(self) -> None:
        tk.Label(self.content, text="Formato: HH:MM con ceros (01:00 a 12:59)", bg=self["bg"], 
                fg="#6B5D4F", font=("Segoe UI", 10)).pack(anchor=tk.W, pady=(0, 15))
        
        tk.Label(self.content, text="⏰ Nueva Alarma:", bg=self["bg"], fg="#2C2416", 
                font=("Segoe UI", 11, "bold")).pack(anchor=tk.W, pady=(0, 5))
        self.alarm_entry = PlaceholderEntry(self.content, placeholder="02:30", font=("Segoe UI", 12),
                                           bg="#FFFFFF", fg="#2C2416", relief="solid", bd=1)
        self.alarm_entry.pack(fill=tk.X, ipady=8, pady=(0, 15))
        
        ref_frame = tk.Frame(self.content, bg=self["bg"])
        ref_frame.pack(fill=tk.X, pady=(0, 5))
        tk.Label(ref_frame, text="📍 Alarma de Referencia:", bg=self["bg"], fg="#2C2416",
                font=("Segoe UI", 11, "bold")).pack(side=tk.LEFT)
        help_label = tk.Label(ref_frame, text="ⓘ", bg=self["bg"], fg="#8B7355",
                             font=("Segoe UI", 12, "bold"), cursor="hand2")
        help_label.pack(side=tk.LEFT, padx=(5, 0))
        help_label.bind("<Button-1>", lambda e: messagebox.showinfo("Hora de Referencia",
            "Se usa para insertar ANTES o DESPUÉS de otra alarma.\n\nEjemplo:\n"
            "• Alarmas: 07:00, 02:00\n• Agregar 12:00 antes de 02:00\n"
            "• Nueva: 12:00, Referencia: 02:00\n• Presiona 'Insertar Antes de...'"))
        
        self.reference_entry = PlaceholderEntry(self.content, placeholder="09:00", font=("Segoe UI", 12),
                                               bg="#FFFFFF", fg="#2C2416", relief="solid", bd=1)
        self.reference_entry.pack(fill=tk.X, ipady=8, pady=(0, 20))
        
        for text, cmd, tip in [
            ("➕ Agregar al Inicio", self._insert_start, "Agrega al principio"),
            ("➕ Agregar al Final", self._insert_end, "Agrega al final"),
            ("🔍 Buscar Alarma", self._search, "Busca una alarma"),
            ("⬅️ Insertar Antes de...", self._insert_before, "Inserta ANTES de la referencia"),
            ("➡️ Insertar Después de...", self._insert_after, "Inserta DESPUÉS de la referencia"),
            ("🗑️ Eliminar Alarma", self._delete_value, "Elimina una alarma"),
            ("🔄 Invertir Orden", self._reverse, "Invierte el orden"),
            ("🧹 Limpiar Todo", self._clear, "Elimina todas")
        ]:
            StyledButton(self.content, text, cmd, tip).pack(fill=tk.X, pady=3)
        
        self.status_var = tk.StringVar(value="✅ Sistema listo")
        tk.Label(self.content, textvariable=self.status_var, bg="#FAF8F5", fg="#8B7355",
                font=("Segoe UI", 10, "bold"), anchor="w", padx=10, pady=8).pack(fill=tk.X, pady=(15, 0))
    
    def _clear_inputs(self) -> None:
        self.alarm_entry.delete(0, tk.END)
        self.alarm_entry._show_placeholder()
        self.reference_entry.delete(0, tk.END)
        self.reference_entry._show_placeholder()
    
    def _validate_time(self, time_str: str) -> bool:
        return bool(re.match(r'^(0[1-9]|1[0-2]):([0-5][0-9])$', time_str))
    
    def _process(self, result, refresh: bool = True) -> None:
        self.status_var.set(f"{'✅' if result.success else '⚠️'} {result.message}")
        if result.success:
            self._clear_inputs()
            self.reset_nav()
        if refresh:
            self.on_update()
    
    def _insert_start(self) -> None:
        value = self.alarm_entry.get().strip()
        if not value:
            return messagebox.showerror("Error", "Debes ingresar una hora")
        if not self._validate_time(value):
            return messagebox.showerror("Error", "Formato inválido.\nUsa HH:MM (01:00 a 12:59)")
        if self.controller.search_value(value).success:
            return messagebox.showerror("Error", f"La alarma {value} ya existe.")
        self._process(self.controller.insert_start(value))
    
    def _insert_end(self) -> None:
        value = self.alarm_entry.get().strip()
        if not value:
            return messagebox.showerror("Error", "Debes ingresar una hora")
        if not self._validate_time(value):
            return messagebox.showerror("Error", "Formato inválido.\nUsa HH:MM (01:00 a 12:59)")
        if self.controller.search_value(value).success:
            return messagebox.showerror("Error", f"La alarma {value} ya existe.")
        self._process(self.controller.insert_end(value))
    
    def _insert_before(self) -> None:
        target, value = self.reference_entry.get().strip(), self.alarm_entry.get().strip()
        if not value or not target:
            return messagebox.showerror("Error", "Debes llenar ambos campos")
        if not self._validate_time(value) or not self._validate_time(target):
            return messagebox.showerror("Error", "Formato inválido (01:00 a 12:59)")
        if not self.controller.search_value(target).success:
            return messagebox.showerror("Error", f"La referencia {target} no existe.")
        if self.controller.search_value(value).success:
            return messagebox.showerror("Error", f"La alarma {value} ya existe.")
        self._process(self.controller.insert_before(target, value))
    
    def _insert_after(self) -> None:
        target, value = self.reference_entry.get().strip(), self.alarm_entry.get().strip()
        if not value or not target:
            return messagebox.showerror("Error", "Debes llenar ambos campos")
        if not self._validate_time(value) or not self._validate_time(target):
            return messagebox.showerror("Error", "Formato inválido (01:00 a 12:59)")
        if not self.controller.search_value(target).success:
            return messagebox.showerror("Error", f"La referencia {target} no existe.")
        if self.controller.search_value(value).success:
            return messagebox.showerror("Error", f"La alarma {value} ya existe.")
        self._process(self.controller.insert_after(target, value))
    
    def _delete_value(self) -> None:
        if self.controller.list_size == 0:
            return messagebox.showwarning("Advertencia", "No hay alarmas")
        value = self.alarm_entry.get().strip()
        if not value:
            return messagebox.showerror("Error", "Debes ingresar la hora")
        if not self._validate_time(value):
            return messagebox.showerror("Error", "Formato inválido")
        if not self.controller.search_value(value).success:
            return messagebox.showerror("Error", f"La alarma {value} no existe.")
        self._process(self.controller.delete_value(value))
    
    def _search(self) -> None:
        if self.controller.list_size == 0:
            return messagebox.showinfo("Información", "No hay alarmas")
        value = self.alarm_entry.get().strip()
        if not value:
            return messagebox.showerror("Error", "Debes ingresar una hora")
        if not self._validate_time(value):
            return messagebox.showerror("Error", "Formato inválido")
        
        result = self.controller.search_value(value)
        if result.success:
            alarms = self.controller.view_forward()
            try:
                index = alarms.index(value)
                if self.clock_panel:
                    self.clock_panel.current_alarm_index = index
                    self.clock_panel.update_display()
                messagebox.showinfo("Búsqueda", 
                    f"✅ Alarma: {value}\n📍 Posición: {index + 1}/{len(alarms)}\n🎯 Nodo actualizado")
            except ValueError:
                messagebox.showinfo("Búsqueda", f"✅ {result.message}")
        else:
            messagebox.showwarning("Búsqueda", f"⚠️ La alarma {value} no existe")
    
    def _reverse(self) -> None:
        if self.controller.list_size == 0:
            return messagebox.showwarning("Advertencia", "No hay alarmas")
        
        alarms_before = self.controller.view_forward()
        current_index = self.clock_panel.current_alarm_index if self.clock_panel else 0
        current_alarm = alarms_before[current_index] if alarms_before and 0 <= current_index < len(alarms_before) else None
        
        result = self.controller.reverse_list()
        
        if result.success:
            if current_alarm and self.clock_panel:
                alarms_after = self.controller.view_forward()
                try:
                    self.clock_panel.current_alarm_index = alarms_after.index(current_alarm)
                except ValueError:
                    self.clock_panel.current_alarm_index = 0
            
            self.status_var.set(f"✅ {result.message}")
            self._clear_inputs()
            self.on_update()
    
    def _clear(self) -> None:
        if self.controller.list_size == 0:
            return messagebox.showinfo("Información", "No hay alarmas")
        if messagebox.askyesno("Confirmar", "¿Eliminar todas las alarmas?"):
            self._process(self.controller.clear_list())
