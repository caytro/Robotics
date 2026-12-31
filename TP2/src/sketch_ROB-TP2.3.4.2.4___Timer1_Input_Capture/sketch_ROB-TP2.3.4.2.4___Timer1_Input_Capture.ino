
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
