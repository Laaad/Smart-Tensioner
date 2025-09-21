# Contains the state machine for the bolt tightening process.

from transitions import Machine
import threading
import time
from db.db_log import start_logging_thread

states = ['idle', 'position_tensioner', 'build_pressure', 'tighten_nut', 'release_pressure', 'unpose', 'error']

transitions = [
    {'trigger': 'start', 'source': 'idle', 'dest': 'position_tensioner', 'conditions': 'is_ready'},
    {'trigger': 'place_tensioner', 'source': 'position_tensioner', 'dest': 'build_pressure', 'conditions': 'is_sensor_active'},
    {'trigger': 'start_pump', 'source': 'build_pressure', 'dest': 'tighten_nut', 'conditions': 'is_target_pressure_reached'},
    {'trigger': 'start_motor', 'source': 'tighten_nut', 'dest': 'release_pressure', 'conditions': 'is_torque_limit_reached'},
    {'trigger': 'stop_pump', 'source': 'release_pressure', 'dest': 'unpose', 'conditions': 'is_pressure_released'},
    {'trigger': 'reset', 'source': 'unpose', 'dest': 'idle'},
    {'trigger': 'error_occured', 'source': '*', 'dest': 'error'}, 
]

class SmartTensioner():

    def __init__(self, bolts):
        self.machine = Machine(model=self, states=states, transitions=transitions, initial='idle')
        self.bolts = bolts
        self.current_bolt_index = 0
        self.bolt_count = len(bolts)
        self.current_pressure = 0
        self.target_pressure = 0
        self.sensor_active = True
        self.torque_limit = True #boolean to check if torque limit reached
        self.mutex = threading.Lock()

    def on_enter_position_tensioner(self):
        if self.sensor_active:
            print("Sensor is active, Attaching to the bolt thread.")
        else:
            print("Sensor is not active! Transitioning to error state.")
    
    def on_enter_build_pressure(self):
        print(f"Building up pressure to {self.target_pressure}")

    def on_enter_tighten_nut(self):
        if self.torque_limit:
            print("Tightening motor started to reach the torque limit.")
        else:
            print("Tightening motor could not reach the torque limit.")

    def on_enter_release_pressure(self):
        print("Stopping the pressure pump")

    def on_enter_unpose(self):
        if self.bolt_count > self.current_bolt_index:
            print("Bolt number", self.current_bolt_index + 1, "is tightened \n moving up to the next bolt")
            self.current_bolt_index += 1
        else:
            print("All the bolts are tightened. Resetting to the idle state.")

        
    def is_ready(self):
        return True

    def is_sensor_active(self):
        return self.sensor_active 

    def is_target_pressure_reached(self):
        max_attempts = 4
        attempt = 0
        while self.current_pressure < self.target_pressure and attempt < max_attempts:
            time.sleep(2)
            self.current_pressure += 1000
            print(f"Attempt {attempt + 1}: Current pressure is {self.current_pressure}")
            
            attempt += 1

        if self.current_pressure >= self.target_pressure:
            print("Target pressure reached.")
            return True
        else:
            print("Failed to reach target pressure after 4 attempts.")
            return False

    def is_torque_limit_reached(self):
        return self.torque_limit

    def is_pressure_released(self):
        max_attempts = 4
        attempt = 0
        while self.current_pressure >= 0 and attempt < max_attempts:
            time.sleep(2)
            self.current_pressure -= 1000
            print(f"Attempt {attempt + 1}: Current pressure is {self.current_pressure}")
            
            attempt += 1

        if self.current_pressure <= 0 :
            print("Pressure released.")
            return True
        else:
            print("Failed to release pressure after 4 attempts.")
            return False



    def execute_bolt_tightening(self):

        for bolt in self.bolts:
            self.target_pressure = bolt.target_pressure
            start_logging_thread(bolt.bolt_number, self.current_pressure)
            self.start()
            self.place_tensioner()
            self.start_pump()
            self.start_motor()
            self.stop_pump()
            self.reset()
