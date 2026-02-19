from pyscript import document, when  # type:ignore
from js import window  # type:ignore


# --- 1. Class แม่ ---
class Vehicle:
    def __init__(self):
        self.sound_text = ""
        self.display_text = ""

    def make_noise(self):
        # สั่งให้ Browser พูด
        if self.sound_text:
            utterance = window.SpeechSynthesisUtterance.new(self.sound_text)
            utterance.lang = "th-TH"
            window.speechSynthesis.speak(utterance)
        return self.display_text


# --- 2. Class ลูก ---
class Car(Vehicle):
    def __init__(self):
        self.sound_text = "บรื้น บรื้น บรื้น"
        self.display_text = "🚗 รถยนต์กำลังวิ่ง!"


class Motorcycle(Vehicle):
    def __init__(self):
        self.sound_text = "แบร๊นน แบร๊นน"
        self.display_text = "🏍️ มอเตอร์ไซค์กำลังวิ่ง!"


class Train(Vehicle):
    def __init__(self):
        self.sound_text = "ปู๊น ปู๊น"
        self.display_text = "🚆 รถไฟกำลังวิ่ง!"


class Airplane(Vehicle):
    def __init__(self):
        self.sound_text = "วู้วววว"
        self.display_text = "✈️ เครื่องบินกำลังบิน!"


# --- 3. ปุ่ม ---
@when("click", "#btn_sound")
def play_sound(event):
    choice = document.getElementById("vehicle_selector").value
    vehicle = None

    if choice == "car":
        vehicle = Car()
    elif choice == "motorcycle":
        vehicle = Motorcycle()
    elif choice == "train":
        vehicle = Train()
    elif choice == "airplane":
        vehicle = Airplane()

    if vehicle:
        text = vehicle.make_noise()
        document.getElementById("output").innerText = text