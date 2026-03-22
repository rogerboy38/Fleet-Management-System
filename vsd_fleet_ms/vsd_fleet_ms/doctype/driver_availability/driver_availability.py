import frappe
from frappe.model.document import Document

class DriverAvailability(Document):
    def validate(self):
        if self.end_datetime <= self.start_datetime:
            frappe.throw("End datetime must be after start datetime.")
        # Check for overlapping slots
        overlaps = frappe.db.sql("""
            SELECT name FROM `tabDriver Availability`
            WHERE driver = %s AND name != %s
            AND status != 'Off-duty'
            AND start_datetime < %s AND end_datetime > %s
        """, (self.driver, self.name or '', self.end_datetime, self.start_datetime))
        if overlaps:
            frappe.throw(f"Overlapping availability slot exists: {overlaps[0][0]}")
