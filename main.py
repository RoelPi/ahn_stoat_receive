import time
import sys

from sx1262 import SX1262

# Initialiseer de LoRa module
try:
    lora = SX1262(spi_bus=1, clk=10, mosi=11, miso=12, cs=3, irq=20, rst=15, gpio=2)

    # Zelfde instellingen als de zender
    lora.begin(freq=868, bw=125, sf=9, cr=8, syncWord=0x12)
    print("LoRa ontvanger klaar.")

    # Optionele diagnose: op sommige firmware/lib versies kan dit falen
    try:
        version_buf = bytearray(1)
        state = lora.readRegister(0x0320, version_buf, 1)
        if state == 0:
            print(f"LoRa probe-byte: {hex(version_buf[0])}")
        else:
            print(f"Waarschuwing: register-check overgeslagen (status {state})")
    except Exception as diag_err:
        print(f"Waarschuwing: register-check niet beschikbaar ({diag_err})")

except Exception as e:
    print(f"Kritieke fout bij het opstarten: {e}")
    sys.exit()


print("Wachten op berichten...")

while True:
    try:
        # Deze library geeft bytes terug of None als er niets is
        payload = lora.recv()

        if payload:
            try:
                bericht = payload.decode("utf-8")
            except Exception:
                bericht = str(payload)

            print("Bericht ontvangen:", bericht)

        # Kleine pauze om busy-loop te voorkomen
        time.sleep(0.2)

    except Exception as e:
        print("Ontvangen mislukt, module afgesloten:", e)
        break
