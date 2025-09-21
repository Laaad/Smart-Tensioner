#Sample example of bolts

from state_machine.bolt import Bolt

bolts = [
    Bolt(bolt_number=1, target_pressure=2000, torque_limit=15),
    Bolt(bolt_number=2, target_pressure=2500, torque_limit=16),
    Bolt(bolt_number=3, target_pressure=2200, torque_limit=12),
]