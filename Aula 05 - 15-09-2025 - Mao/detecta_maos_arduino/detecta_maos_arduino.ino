// Defina o pino onde o LED está conectado
const int ledPin = 13;

void setup() {
  // Inicia a comunicação serial a 9600 bits por segundo
  Serial.begin(9600);
  // Define o pino do LED como saída
  pinMode(ledPin, OUTPUT);
  // Garante que o LED está desligado ao iniciar
  digitalWrite(ledPin, LOW);
}

void loop() {
  // Verifica se há dados disponíveis para leitura na porta serial
  if (Serial.available() > 0) {
    // Lê o caractere recebido
    char comando = Serial.read();

    // Se o comando for 'H', acende o LED
    if (comando == 'H') {
      digitalWrite(ledPin, HIGH);
    }
    // Se o comando for 'L', apaga o LED
    else if (comando == 'L') {
      digitalWrite(ledPin, LOW);
    }
  }
}