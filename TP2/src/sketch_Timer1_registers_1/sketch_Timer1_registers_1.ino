void setup() {
  // put your setup code here, to run once:
  Serial.begin(115200);
  TCCR1A = 0;
  TCCR1B = 0;
  TCNT1 = 0;

  TCCR1B = (1 << CS11);
  Serial.println(CS11);
  Serial.println(TCCR1B);
}

void loop() {
  // put your main code here, to run repeatedly:
  

  
  
  delay(100);
}
