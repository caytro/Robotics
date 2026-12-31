# ROB – TP2.3.4.2.5 – Capture des fronts montants et descendants

# Objectif : Mesurer simultanément la période et le duty_cycle

              t0         t1                           t2         t3
              ↑          ↓                            ↑          ↓
              ┌──────────┐                            ┌──────────┐
              │          │                            │          │
    ──────────┘          └────────────────────────────┘          └────

              |-- HIGH --|
                         |------------ LOW -----------|
              |--------------- PERIOD ----------------|
                                                      |-- HIGH --|


## Principe

                            TIMER1
                       ┌──────────────┐
    Horloge 2 MHz ────►│   TCNT1      │
                       └──────┬───────┘
                              │
                              ▼
                       ┌──────────────┐
    Signal PWM ───────►│ Input Capture│
        D8 / ICP1      │ ICR1         │
                       └──────┬───────┘
                              │
                              ▼
                        Programme Arduino
                              │
                ┌─────────────┴─────────────┐
                ▼                           ▼
        Dernier front montant      Dernier front descendant
                │                           │
                └─────────────┬─────────────┘
                              ▼
                      Calcul HIGH / LOW
                      Calcul PERIOD
                      Calcul FREQUENCY
                      Calcul DUTY CYCLE                                                    

## Registres

| Registre | Taille | Fonction |
|---|---:|---|
| `TCCR1A` | 8 bits | Configuration du Timer1 |
| `TCCR1B` | 8 bits | Configuration, prescaler et sélection du front |
| `TCNT1` | 16 bits | Valeur courante du compteur |
| `ICR1` | 16 bits | Valeur capturée lors d'un front |
| `TIMSK1` | 8 bits | Activation des interruptions |
| `TIFR1` | 8 bits | Indicateurs d'événements matériels |

### TCCR1B


    Bit     7      6      5      4      3      2      1      0
        +------+------+------+------+------+------+------+------+
        | ICNC1| ICES1|  --  | WGM13| WGM12| CS12 | CS11 | CS10 |
        +------+------+------+------+------+------+------+------+


| Bit | Fonction |
|---|---|
| `ICNC1` | Activation du filtre antiparasite Input Capture |
| `ICES1` | Sélection du front montant ou descendant |
| `WGM13` | Mode de fonctionnement |
| `WGM12` | Mode de fonctionnement |
| `CS12` | Sélection de l'horloge |
| `CS11` | Sélection de l'horloge |
| `CS10` | Sélection de l'horloge |

## Code Arduino

```C
uint8_t state;
// state=0 -> INIT ; state=1 -> HIGH ; state=2 => LOW
uint16_t t0, t1, t2;

void setup() {
    Serial.begin(115200);
    Serial.println("Hello !");
    
    TCCR1A = 0;
    TCCR1B = 0;
    TCNT1 = 0;
    TCCR1B |= (1 << CS11);
    state = 0;
    clearICF1();
    confRisingFront();
     
}





void clearICF1(){
  TIFR1 = (1 << ICF1);
}

void confRisingFront(){
  TCCR1B |= (1 << ICES1);
}

void confDescendingFront(){
  TCCR1B &= ~(1 << ICES1);
}




void loop() {
  
  if (TIFR1 & (1<< ICF1)) {
    if(state  == 0){ // INIT First LOW -> HIGH
      t0 = ICR1;
      state = 1;
      confDescendingFront();
      clearICF1();
    
    }
    else if(state == 1){ // HIGH->LOW
      t1 = ICR1;
      confRisingFront();
      clearICF1();
    
      state = 2;
    }
    else { // LOW-> HIGH
      t2 = ICR1;
      confDescendingFront();
      clearICF1();
      state = 1;
      uint16_t high = t1 - t0;
      uint16_t low = t2 - t1;
      uint16_t period = high + low;
      t0 = t2;
      Serial.print("High : ");
      Serial.print(high);
      Serial.print(" | Low : ");
      Serial.print(low);
      Serial.print(" | Period : ");
      Serial.println(period);
    }
    
    

  }
    
}
```