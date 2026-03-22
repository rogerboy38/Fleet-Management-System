import frappe
from frappe.model.document import Document

class TransportReview(Document):
    def validate(self):
        if self.rating and (self.rating < 0 or self.rating > 1):
            frappe.throw("Rating must be between 0 and 1 (Frappe Rating scale).")
