import time
import requests
import RPi.GPIO as GPIO

BOT_TOKEN = "8948651388:AAHSDRly3gaM-NDsDOChg2rW5s9_QBD1CCg"
CHAT_ID = "8827528135"

GPIO.setmode(GPIO.BOARD)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

button_pressed = False

while True:
    if GPIO.input(7) == GPIO.HIGH and not button_pressed:
        print("Someone pressed the alert button!")

        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            json={
                "chat_id": CHAT_ID,
                "text": "Someone pressed the alert button!"
            }
        )

        button_pressed = True

    elif GPIO.input(7) == GPIO.LOW:
        button_pressed = False

    time.sleep(0.1)
    
