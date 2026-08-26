#include <WiFi.h> //package for wifi

const char* ssid = "Upstairs Wifi"; //name of wifi
const char* password = "2145002905"; //wifi password

void setup() {
  Serial.begin(115200);//speed at which this sends data
  WiFi.begin(ssid, password); //tells ESP32 to connect to wifi
  Serial.print("Connecting To Wifi");

  while(WiFi.status() != WL_CONNECTED){ //loop that shows whether connected or not
    delay(500); //wait 500ms before checking again
    Serial.print("."); 
    }

    Serial.println();
    Serial.println("Conneected!");

    Serial.print("ESP32 IP Adress: ");
    Serial.println(WiFi.localIP());
}

void loop() {

  delay(10);
}
