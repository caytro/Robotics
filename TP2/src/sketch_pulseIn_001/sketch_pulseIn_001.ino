// PWM analyser

const int pin  = 8;
unsigned long durationHigh = 0;
unsigned long durationLow = 0;
const unsigned long timeout = 50000;

void setup()
{
    pinMode(pin,INPUT);
    Serial.begin(115200);
    Serial.println("Start...");
}

void loop()
{
    // noInterrupts();
    durationHigh = pulseInLong(pin, HIGH, timeout);
    durationLow = pulseInLong(pin, LOW, timeout);
    // interrupts();

    unsigned long period = durationHigh + durationLow;
    if (durationHigh > 0 && durationLow > 0)  {
      float dutyCycle= (float)durationHigh / period * 100; 
      float frequency = 1000000.0 / period;
      Serial.print("High : ");
      Serial.print(durationHigh);
      Serial.print(" us | Low : ");
      Serial.print(durationLow);
      Serial.print(" us | Period : ");
      Serial.print(period);
      Serial.print(" us | Freq : ");
      Serial.print(frequency);
      Serial.print(" Hz | Duty cycle : ");
      Serial.print(dutyCycle);
      Serial.println(" %");
    }
    
}
