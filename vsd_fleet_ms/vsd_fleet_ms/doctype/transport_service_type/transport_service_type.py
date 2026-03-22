import frappe
from frappe.model.document import Document

class TransportServiceType(Document):
    def validate(self):
        if self.is_default:
            # Unset other defaults
            frappe.db.sql("""UPDATE `tabTransport Service Type` SET is_default=0 WHERE name != %s""", self.name)

    def calculate_price(self, distance_km, time_minutes=0):
        """Calculate trip price based on distance and time."""
        price = self.base_price or 0
        extra_distance = max(0, distance_km - (self.base_distance or 0))
        price += extra_distance * (self.price_per_km or 0)
        price += time_minutes * (self.price_per_minute or 0)
        return price
