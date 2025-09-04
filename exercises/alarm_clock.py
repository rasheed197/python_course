# Python Alarm Clock

import time
import pygame
import datetime

def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}")
    sound_file = "72_bundesliga.mp3"
    is_running = True
    
    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)
        
        if current_time == alarm_time:
            print("WAKE UP! ⏰")
            
            # Play the alarm music
            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()
            
            # The alarm stops in 1sec, this while loop will make it play until the song finishes
            while pygame.mixer.music.get_busy(): 
                time.sleep(1)
            
            is_running = False
        
        time.sleep(1)

if __name__=='__main__':
    alarm_time = input("Enter the alarm time (HH:MM:SS): ")
    set_alarm(alarm_time)
