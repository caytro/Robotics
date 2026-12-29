#! /usr/bin/python3

# ROB – TP2.3.1 – Génération d'un premier signal PWM


from gpiozero import PWMOutputDevice
from gpiozero.pins.lgpio import LGPIOFactory
from time import sleep
import sys

GPIO_PIN = 18
FREQUENCY = 50
PULSE_WIDTH_US = 1500

def pulse_to_duty_cycle(pulse_width_us: float, frequency: float) -> float:
    return pulse_width_us * 1e-6 * frequency

period = 1 / FREQUENCY
duty_cycle = (PULSE_WIDTH_US / period) * 1e-6

print (f'{"GPIO":>20}', ": ", GPIO_PIN)
print(f'{"Frequency":>20}', ": ", FREQUENCY )
print(f'{"Period":>20}', ": ", period )
print(f'{"Pulse width":>20}', ": ", PULSE_WIDTH_US, " us" )
print(f'{"Duty cycle":>20}', ": ", duty_cycle * 100, " %" )
print(f'{"pwm value":>20}', ": ", duty_cycle)

factory = LGPIOFactory()

try:
    with PWMOutputDevice(
        GPIO_PIN,
        frequency=FREQUENCY,
        initial_value=0,
        pin_factory=factory
    ) as pwm:

        print("PWM Started...")
        print("Position 1")
        pwm.value = pulse_to_duty_cycle(1300, FREQUENCY)
        sleep(10)

        print("Position 2")
        pwm.value = pulse_to_duty_cycle(1400, FREQUENCY)
        sleep(10)

        print("Position 3")
        pwm.value = pulse_to_duty_cycle(1500, FREQUENCY)
        sleep(10)

        print("Position 4")
        pwm.value = pulse_to_duty_cycle(1600, FREQUENCY)
        sleep(10)

        print("Position 5")
        pwm.value = pulse_to_duty_cycle(1700, FREQUENCY)
        sleep(10)

        print("Position 1")
        pwm.value = pulse_to_duty_cycle(1300, FREQUENCY)
        sleep(10)


except KeyboardInterrupt:
    print("Interruption clavier détectée")

finally:
    factory.close()

print("PWM stopped.")