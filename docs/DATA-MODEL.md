# Data model

- User (role) owns reservations.
- Property owns RoomType records.
- RoomType has physical inventory, capacity, price and amenities.
- Reservation references a room type and traveler; date range is `[checkIn, checkOut)`.
- Payment is one-to-one with a reservation and stores sandbox provider reference/status only.
- AuditEvent is the extension point for immutable operational history.

Money uses PostgreSQL Decimal. Add production migrations and stronger exclusion constraints/per-night inventory rows before a high-volume launch. Reservation overlap query treats confirmed bookings as blocking and unexpired holds as blocking. Expiry worker only transitions holds still in HOLD state after expiry.
