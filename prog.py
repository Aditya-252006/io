import time
import sys
import RPi.GPIO as GPIO

path = '/home/pi/ETS_IoT KIT demo/DemoCode/BME280'
sys.path.append(path)
import BME280lib as bme

SERVO_PIN = 18
GPIO.setmode(GPIO.BCM)
GPIO.setup(SERVO_PIN, GPIO.OUT)

pwm = GPIO.PWM(SERVO_PIN, 50)
pwm.start(0)

def set_angle(angle):
    duty = 2 + (angle / 18)
    GPIO.output(SERVO_PIN, True)
    pwm.ChangeDutyCycle(duty)
    time.sleep(0.5)
    GPIO.output(SERVO_PIN, False)
    pwm.ChangeDutyCycle(0)

set_angle(0)

try:
    while True:
        t, p, h = bme.readBME280All()
        print('Temperature:', round(t, 2), '°C')

        if t > 26:
            print('Temp > 26°C: Servo ACTIVATED (90 deg)')
            set_angle(90)
        else:
            print('Temp <= 26°C: Servo IDLE (0 deg)')
            set_angle(0)

        time.sleep(2)

except KeyboardInterrupt:
    print('Program stopped')
    pwm.stop()
    GPIO.cleanup()
