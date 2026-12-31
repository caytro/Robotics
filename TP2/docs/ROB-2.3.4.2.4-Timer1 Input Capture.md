# ROB-2.3.4.2.4-Timer1 Input Capture

                        ATmega328P
            ┌─────────────────────────────────────┐
            │                                     │
    16 MHz ─┼─► Prescaler /8 ──► TCNT1 (16 bits)  │
            │                         │           │
            │                         │           │
            │                         ▼           │
            │                    ICR1 (16 bits)   │
            │                         ▲           │
            │                         │           │
    PWM ────┼─► ICP1 (D8) ──► Détection de front  │
            │                         │           │
            │                         ▼           │
            │                  Interruption       │
            └─────────────────────────────────────┘

| Registre | Bit | Position | Fonction |
|---|---|---:|---|
| `TCCR1B` | `ICES1` | 6 | Sélection du front |
| `TCCR1B` | `ICNC1` | 7 | Filtre antiparasite |
| `TIMSK1` | `ICIE1` | 5 | Activation de l'interruption Input Capture |
| `TIFR1`  | `ICF1`  | 5 | Indicateur de capture effectuée |  

Tip

```C
if (TIFR1 & (1 << ICF1)) {
    // Une capture a eu lieu
}
```

```C

void setup() {
    Serial.begin(115200);

    TCCR1A = 0;
    TCCR1B = 0;
    TCNT1 = 0;
    TCCR1B = (1 << CS11);
    TIMSK1 = (1 << ICES1) ;
}

void loop() {
  if (TIFR1 & (1<< ICF1)) {
    uint16_t capture = ICR1;
    TIFR1 = (1 << ICF1);
    Serial.println(capture);
  }
    
}
```