# The GUI is a tkinter application with a single button that, when clicked,
# calls the function loop_once() from the state_machine.py file.

import tkinter as tk
from state_machine.state_machine import SmartTensioner
from db.models import Base, engine
from bolts_sample import bolts

def main():

    tensioner = SmartTensioner(bolts=bolts)


    def update_pressure(val):
        tensioner.current_pressure = int(val)
        pressure_label.config(text=f"Current Pressure: {tensioner.current_pressure}")
    
    def toggle_sensor():
        tensioner.sensor_active = bool(sensor_var.get())
        sensor_label.config(text=f"Sensor is {'Active' if tensioner.sensor_active else 'Inactive'}")

    def torque_limit_reached():
        tensioner.torque_limit = bool(torque_var.get())
        print(tensioner.torque_limit)
        torque_label.config(text=f"Torque limit {'reached' if tensioner.torque_limit else 'not reached'}")


    root = tk.Tk()
    root.title("State Machine")
    root.geometry("300x250")

    pressure_slider = tk.Scale(root, from_=0, to=5000, orient=tk.HORIZONTAL, label="Pressure", command=update_pressure)
    pressure_slider.pack()

    pressure_label = tk.Label(root, text=f"Current Pressure: {tensioner.current_pressure}")
    pressure_label.pack()

    
    sensor_var = tk.IntVar(value=1)
    sensor_checkbutton = tk.Checkbutton(root, text="Sensor Active", variable=sensor_var, command=toggle_sensor)
    sensor_checkbutton.pack()

    sensor_label = tk.Label(root, text="Sensor is Active")
    sensor_label.pack()
   

    torque_var = tk.IntVar(value=1) 
    torque_checkbutton = tk.Checkbutton(root, text="Torque limit reached", variable=torque_var, command=torque_limit_reached)
    torque_checkbutton.pack()

    torque_label = tk.Label(root, text="Torque limist reached")
    torque_label.pack()

   
    button = tk.Button(root, text="Start", command=tensioner.execute_bolt_tightening)
    button.pack()

    root.mainloop()

    Base.metadata.create_all(engine)

if __name__ == "__main__":
    main()