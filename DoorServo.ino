#include <WiFi.h> //package for wifi
#include <WebServer.h> //allows a tiny web server
#include <ESP32Servo.h>

WebServer server(80); //creates a webserver with 80 as the port number

const char* ssid = "Upstairs Wifi"; //name of wifi
const char* password = "2145002905"; //wifi password
Servo servo;
const int servoPin = 19;

void setup() {
  servo.attach(servoPin);
  servo.write(0);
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

    server.on("/open", doorOpen);
    server.on("/closed", doorClosed); //when the ip/closed is typed this cmd is ran 
    server.begin(); //starts server
    Serial.println("Server Started");
}
void doorOpen(){
  servo.write(180);
  Serial.println("Door Open");
  server.send(200, "text/plain", "Door Open"); //200 means succesfuly sent, 404 mans not found, 500 server error
}
void doorClosed(){
  servo.write(0);
  Serial.println("Door Closed");
  server.send(200, "text/plain", "Door Closed");
}

void loop() {
  server.handleClient(); //check if there is communication
  delay(10);
}
