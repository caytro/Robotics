/*
   Code 23 - Edurobot.ch, destiné à l'Arduino
   Objectif : Faire bouger le bras d'un servomoteur dans un sens puis dans l'autre, indéfiniment
*/

//*****EN-TÊTE DECLARATIF*****


void setup()
{
    pinMode(13,OUTPUT);
}

void loop()
{
    for (int cpt = 0; cpt <=1; cpt ++){ 
        digitalWrite(13, HIGH); // Sets the digital pin 13 on
        delay(1000);            // Waits for a second
        digitalWrite(13, LOW);  // Sets the digital pin 13 off
        delay(1000); 
    }

    
}
