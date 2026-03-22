import frappe
from frappe.model.document import Document

class TransportPaymentLedger(Document):
    def validate(self):
        self.total_amount = (self.card_payment or 0) + (self.cash_payment or 0) + (self.credit_applied or 0) - (self.promo_discount or 0)

    def on_submit(self):
        # Increment promo code usage if applied
        if self.promo_code:
            promo = frappe.get_doc("Transport Promo Code", self.promo_code)
            promo.used_count = (promo.used_count or 0) + 1
            promo.save(ignore_permissions=True)
