import time
from db.models import get_db, Event
from datetime import datetime, timezone
import threading


log_mutex = threading.Lock()

def log_event(bolt_number, current_pressure):
    while True:
        db = next(get_db()) 

        event = Event(
            timestamp=datetime.now(timezone.utc),
            bolt_number=bolt_number,
            current_pressure=current_pressure
        )

        db.add(event)
        db.commit()

        time.sleep(1)


def start_logging_thread(bolt_number, current_pressure):
    logging_thread = threading.Thread(target=log_event, args=(bolt_number, current_pressure))
    logging_thread.daemon = True 
    logging_thread.start()