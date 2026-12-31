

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
