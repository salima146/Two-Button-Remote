const int rewindButton = 2;
const int forwardButton = 3;

void setup() {
  Serial.begin(9600);

  pinMode(rewindButton, INPUT_PULLUP);
  pinMode(forwardButton, INPUT_PULLUP);
}

void loop() {
  if (digitalRead(rewindButton) == LOW) {
    Serial.println("REWIND");
    while (digitalRead(rewindButton) == LOW) {
      delay(10);
    }
  }

  if (digitalRead(forwardButton) == LOW) {
    Serial.println("FORWARD");
    while (digitalRead(forwardButton) == LOW) {
      delay(10);
    }
  }

  delay(20);
}
