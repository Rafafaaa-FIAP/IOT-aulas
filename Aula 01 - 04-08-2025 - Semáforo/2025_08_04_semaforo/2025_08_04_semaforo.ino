const int LED_VERMELHO = 11;
const int LED_AMARELO = 12;
const int LED_VERDE = 13;

void setup(){
  pinMode(LED_VERMELHO, OUTPUT);
  pinMode(LED_AMARELO, OUTPUT);
  pinMode(LED_VERDE, OUTPUT);
}

void loop(){
  digitalWrite(LED_VERDE, HIGH);
  delay(5000);
  digitalWrite(LED_VERDE, LOW);
  digitalWrite(LED_AMARELO, HIGH);
  delay(3000);
  digitalWrite(LED_AMARELO, LOW);
  digitalWrite(LED_VERMELHO, HIGH);
  delay(5000);
  digitalWrite(LED_VERMELHO, LOW);
}