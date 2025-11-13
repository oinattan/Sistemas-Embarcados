#define LDR_PIN A0
#define LED_PIN 13
#define RELAY_PIN 8

int threshold = 300; // ajuste conforme ambiente

void setup() {
  Serial.begin(9600);
  pinMode(LED_PIN, OUTPUT);
  pinMode(RELAY_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  digitalWrite(RELAY_PIN, LOW);
  Serial.println("Iniciando Controlador de Ambiente");
}

void loop() {
  int val = analogRead(LDR_PIN);
  Serial.print("LDR: ");
  Serial.println(val);

  if (val < threshold) {
    // escuro -> liga LED/RELAY
    digitalWrite(LED_PIN, HIGH);
    digitalWrite(RELAY_PIN, HIGH);
  } else {
    // claro -> desliga
    digitalWrite(LED_PIN, LOW);
    digitalWrite(RELAY_PIN, LOW);
  }

  delay(250);
}
