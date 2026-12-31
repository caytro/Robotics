uint32_t nextTime;

void setup() {
    Serial.begin(115200);

    TCCR1A = 0;
    TCCR1B = 0;
    TCNT1 = 0;
    TCCR1B = (1 << CS11);

    nextTime = micros() + 100000UL;
}

void loop() {

    if ((int32_t)(micros() - nextTime) >= 0) {

        uint16_t value = TCNT1;

        nextTime += 100000UL;

        Serial.println(value);
    }
}
