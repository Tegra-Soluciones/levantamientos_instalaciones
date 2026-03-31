import frappe
from frappe.model.document import Document
from frappe.utils import getdate, nowdate


class LevantamientoInicial(Document):
    def autoname(self):
        customer = self.cliente or ""
        customer_name = ""

        if customer:
            customer_name = (
                frappe.db.get_value("Customer", customer, "customer_name") or customer
            )

        raw = "".join(ch for ch in (customer_name or "") if ch.isalnum()).upper()
        abbr = (raw[:3] if raw else "CLI").ljust(3, "X")

        date_value = getdate(self.fecha) if self.fecha else getdate(nowdate())
        date_str = date_value.strftime("%Y-%m-%d")

        base = f"LEV-{abbr}-{date_str}"

        if not frappe.db.exists(self.doctype, base):
            self.name = base
            return

        # Evita colisiones si hay varios levantamientos el mismo dia para el mismo cliente
        counter = 1
        while True:
            candidate = f"{base}-{counter:02d}"
            if not frappe.db.exists(self.doctype, candidate):
                self.name = candidate
                return
            counter += 1
