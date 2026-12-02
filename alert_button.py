import time
import RPi.GPIO as GPIO
import requests

GPIO.setmode(GPIO.BOARD)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

BOT_TOKEN = ""
URL = "https://api.telegram.org/bot9119585923:AAEqPhwWScGHIJMQmQRU2XZd11fShBzR3Kg/sendMessage"

while True:
	if GPIO.input(7) == GPIO.HIGH:
		data = {
			"chat_id":"9061991446",
	        	"text": "Someone pressed the alert button!"
		}
		r = requests.post(URL, json=data)
		time.sleep(1)
	time.sleep(0.1)
