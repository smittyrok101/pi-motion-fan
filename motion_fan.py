#!/usr/bin/env python3
"""
PIR Motion Sensor Fan Control for Raspberry Pi
Detects motion, waits 2 minutes, then runs fan for 5 minutes
"""

import RPi.GPIO as GPIO
import time
from datetime import datetime

# GPIO Pin Configuration
PIR_PIN = 17      # PIR sensor input pin
FAN_PIN = 27      # Fan control output pin (connects to transistor/relay)

# Timing Configuration (in seconds)
DELAY_AFTER_MOTION = 120  # 2 minutes wait after motion detected
FAN_RUN_TIME = 300        # 5 minutes fan runtime

# Setup
GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)
GPIO.setup(FAN_PIN, GPIO.OUT)
GPIO.output(FAN_PIN, GPIO.LOW)  # Ensure fan is off initially

def log(message):
    """Print timestamped log message"""
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {message}")

def run_fan_cycle():
    """Wait 2 minutes, then run fan for 5 minutes"""
    log(f"Waiting {DELAY_AFTER_MOTION}s before starting fan...")
    time.sleep(DELAY_AFTER_MOTION)
    
    log(f"Starting fan for {FAN_RUN_TIME}s...")
    GPIO.output(FAN_PIN, GPIO.HIGH)
    time.sleep(FAN_RUN_TIME)
    
    log("Stopping fan")
    GPIO.output(FAN_PIN, GPIO.LOW)

def main():
    log("PIR Motion Sensor Fan Control Starting")
    log(f"PIR Pin: GPIO{PIR_PIN}, Fan Pin: GPIO{FAN_PIN}")
    log("Waiting for PIR sensor to stabilize (30s)...")
    time.sleep(30)  # PIR sensors need time to stabilize
    log("Ready! Monitoring for motion...")
    
    try:
        while True:
            if GPIO.input(PIR_PIN):
                log("Motion detected!")
                run_fan_cycle()
                log("Fan cycle complete. Monitoring for motion...")
            time.sleep(0.1)  # Check every 100ms
            
    except KeyboardInterrupt:
        log("Program stopped by user")
    finally:
        GPIO.output(FAN_PIN, GPIO.LOW)  # Ensure fan is off
        GPIO.cleanup()
        log("GPIO cleanup complete")

if __name__ == "__main__":
    main()
