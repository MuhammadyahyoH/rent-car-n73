from django.db import models


class Category(models.Model):
    """
    Car category / type (e.g., Sedan, SUV, Truck, Luxury, Economy).

    Fields:
    - name: unique category name
    - description: optional text description
    - created_at, updated_at: timestamps
    """
    pass


class Car(models.Model):
    """
    Represents a car available for rental.

    Fields:
    - category: FK → Category
    - brand: e.g. Toyota, BMW
    - model: e.g. Camry, X5
    - year: manufacture year
    - color: car color
    - license_plate: unique plate number
    - daily_rate: Decimal rental price per day
    - is_available: boolean availability flag
    - image: car photo (ImageField via Pillow)
    - description: optional details
    - seats: integer number of seats
    - transmission: choices (automatic / manual)
    - fuel_type: choices (petrol / diesel / electric / hybrid)
    - created_at, updated_at: timestamps

    Relations:
    - orders (Order): bookings for this car
    """
    pass
