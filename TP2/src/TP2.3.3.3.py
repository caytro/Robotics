#! /usr/bin/python3

# TP 2.3.3.3
# Utilisation de PWM matériel 
# Programme Python ou Shell
#        │
#  Interface sysfs
#        │
#  Pilote PWM Linux
#        │
#  Registres du périphérique PWM
#        │
#  ┌─────────────────────────┐
#  │ Horloge matérielle      │
#  │ Compteur matériel       │
#  │ Comparateur matériel    │
#  └────────────┬────────────┘
#               │
#             GPIO18
#               │
#              SG90

from pathlib import Path
import sys
import time
import os

PWM_CHIP = Path("/sys/class/pwm/pwmchip0")
PWM_CHANNEL = 0

PWM_PATH = PWM_CHIP / f"pwm{PWM_CHANNEL}"

FREQUENCY = 50
PERIOD_NS = round(1_000_000_000 / FREQUENCY)

def wait_export_pwm_ready(): 
    begin = time.monotonic()
    timeout = 3
    interval = 0.01
    while not PWM_PATH.exists():
        if (time.monotonic() - begin > timeout):
            raise TimeoutError("Timeout while waiting export pwm ready")
        time.sleep(interval)
    

def wait_pwm_channel_ready():
    begin = time.monotonic()
    timeout = 3
    interval = 0.01

    attributes = ["period", "duty_cycle", "polarity", "enable"]

    while not all(
        os.access(PWM_PATH / item, os.W_OK)
        for item in attributes
    ):
        if time.monotonic() - begin > timeout:
            raise TimeoutError("Timeout while waiting PWM channel ready")

        time.sleep(interval)


def splash():

    print("ROB - TP2.3.3.3 - Hardware PWM\n")

    print(f'{"PWM controller":<20}', ": ", PWM_CHIP)
    print(f'{"PWM channel":<20}', ": ", PWM_CHANNEL)
    print(f'{"Frequency":<20}', ": ", FREQUENCY, " Hz")
    print(f'{"Period":<20}', ": ", PERIOD_NS, " ns\n")

# positions_us  = [1500, 1700, 1500, 1300, 1700]
positions_us  = [1500]
initial_position = 1300
final_position = 1700
exit_code = 0
channel_exported  = False

splash()



try:
    if not PWM_CHIP.exists():
        raise RuntimeError(f"Error controller {PWM_CHIP} not found")
    

    if PWM_PATH.exists(): #already exported
        raise RuntimeError(f"Channel {PWM_CHANNEL} already exported")
    
    print("Exporting PWM channel...")
    begin = time.monotonic()
    (PWM_CHIP / "export").write_text(str(PWM_CHANNEL))
    channel_exported = True
    wait_export_pwm_ready()
    print("PWM exported. Waiting PWM channel ready...")
    wait_pwm_channel_ready()
    print(f"Initialization took {(time.monotonic() - begin) * 1000:.3f} ms")
    print("PWM channel ready")

    print("Configuring PWM...")
    # Désactivation avant tout
    print(f"Disabling PWM channel {PWM_CHANNEL}")
    (PWM_PATH / "enable").write_text(str(0))
    print(f"Set period : {PERIOD_NS} ns...")
    (PWM_PATH / "period").write_text(str(PERIOD_NS))
    print(f"Set duty_cycle : {positions_us[0]} us...")
    (PWM_PATH / "duty_cycle").write_text(str(initial_position * 1000))
    print("Set polarity : normal...")
    (PWM_PATH / "polarity").write_text("normal")
    print(f"Enabling PWM channel {PWM_CHANNEL}...")
    (PWM_PATH / "enable").write_text(str(1))
    time.sleep(1)
    print("Sending positions...")

    for i, position in enumerate(positions_us, start=1):
        print("Position ",str(i), " : ", str(position), "us")
        (PWM_PATH / "duty_cycle").write_text(str(position * 1000))
        time.sleep(120)
    (PWM_PATH / "duty_cycle").write_text(str(final_position * 1000))
    time.sleep(1)

except KeyboardInterrupt:
    print("\nKeyboard interruption detected")
    exit_code = 130

except Exception as e:
    print("Error caught")
    print(type(e).__name__)
    print(e) 
    exit_code = 1

finally:
    if channel_exported:

        try:
            print("Disabling PWM...")
            (PWM_PATH / "enable").write_text("0")

        except Exception as e:
            print(f"Error disabling PWM: {e}")
            exit_code = 1

        try:
            print("Unexporting PWM channel...")
            (PWM_CHIP / "unexport").write_text(str(PWM_CHANNEL))

            print("Check channel release...")

            if PWM_PATH.exists():
                raise RuntimeError("Unable to unexport PWM channel")

            print("OK")

        except Exception as e:
            print(f"Error unexporting PWM: {e}")
            exit_code = 1

sys.exit(exit_code)
