try:
    from machine import Pin, SPI
except ImportError:
    # Desktop lint fallback (module exists on MicroPython target).
    from typing import Any
    Pin = Any
    SPI = Any
import os

# Test de SPI bus handmatig
spi = SPI(1, baudrate=1000000, sck=Pin(10), mosi=Pin(11), miso=Pin(12))
cs = Pin(3, Pin.OUT)
cs.value(1) # Deactiveer Chip Select

print("SPI bus geïnitialiseerd. Als je dit ziet, leeft de Pico nog.")