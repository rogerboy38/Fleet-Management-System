import frappe
from frappe.model.document import Document
from frappe.utils import getdate, nowdate

class TransportPromoCode(Document):
    def validate(self):
        if self.expiry_date and getdate(self.expiry_date) < getdate(nowdate()):
            if self.status == "Active":
                self.status = "Expired"
        if self.max_uses and self.used_count >= self.max_uses:
            if self.status == "Active":
                self.status = "Expired"

    @staticmethod
    def apply_promo(coupon_code, total_amount):
        """Validate and apply a promo code, return discount amount."""
        promo = frappe.get_doc("Transport Promo Code", coupon_code)
        if promo.status != "Active":
            frappe.throw(f"Promo code {coupon_code} is not active.")
        if getdate(promo.expiry_date) < getdate(nowdate()):
            frappe.throw(f"Promo code {coupon_code} has expired.")
        if promo.max_uses and promo.used_count >= promo.max_uses:
            frappe.throw(f"Promo code {coupon_code} usage limit reached.")
        if promo.discount_type == "Percentage":
            discount = total_amount * (promo.discount_value / 100)
        else:
            discount = promo.discount_value
        return min(discount, total_amount)
