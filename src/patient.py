from datetime import datetime

class Patient:
    def __init__(self, queue_number, name, age, concern):
        self.queue_number = queue_number
        self.name         = name
        self.age          = age
        self.concern      = concern
        self.status       = "Waiting"
        self.diagnosis    = ""
        self.prescription = ""
        self.checkin_time = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.done_time    = ""

    def consult(self, diagnosis, prescription):
        self.diagnosis    = diagnosis
        self.prescription = prescription
        self.status       = "Done"
        self.done_time    = datetime.now().strftime("%Y-%m-%d %H:%M")

    def to_dict(self):
        return {
            "queue_number": self.queue_number,
            "name":         self.name,
            "age":          self.age,
            "concern":      self.concern,
            "status":       self.status,
            "diagnosis":    self.diagnosis,
            "prescription": self.prescription,
            "checkin_time": self.checkin_time,
            "done_time":    self.done_time
        }