# Migration Plan: sandbox-enfa1 (Laravel) -> Fleet Management System (Frappe)

## Overview
This branch adds new Frappe doctypes inspired by business logic extracted from
the legacy Laravel application `sandbox-enfa1`. The Laravel app was a pet-services
marketplace; its domain concepts are translated to fleet/transport terminology.

## Domain Translation Map
| Laravel Entity | Fleet MS Analog |
|---|---|
| Dog | Truck (asset being dispatched) |
| Walker (provider) | Truck Driver / Operator |
| Owner (user/client) | Customer / Cargo Owner |
| Walk / Request | Trip / Transportation Order |
| ProviderType | Transport Service Type |
| ProviderAvail | Driver Availability |
| PromoCodes | Transport Promo Code |
| Payments/Ledgers | Transport Payment Ledger |
| WalkerReview/DogReview | Transport Review |

## New Doctypes Added
1. **Transport Promo Code** - Discount coupons (% or fixed) with expiry/usage limits
2. **Transport Service Type** - Pricing tiers (base price, per-km, per-minute)
3. **Driver Availability** - Calendar-based availability slots for drivers
4. **Transport Review** - Customer/driver feedback on completed trips
5. **Transport Payment Ledger** - Payment breakdown per trip (card/cash/credit/promo)

## Controller Translation
| Laravel Controller | Fleet Analog |
|---|---|
| DogController | TruckController (trip request flow) |
| OwnerController | CustomerController (auth, profile, payments) |
| WalkerController | DriverController (accept/decline, availability) |
| AdminController | FleetAdminController (dashboard, reports, CRUD) |

## Implementation Priority
1. Transport Promo Code (self-contained)
2. Transport Service Type (pricing logic)
3. Driver Availability (calendar integration)
4. Transport Payment Ledger (payment tracking)
5. Transport Review (feedback, lower priority)
6. Enhanced Reports with CSV export (last phase)
