# เรียกใช้ไลบรารี novapi สำหรับควบคุมบอร์ด
import novapi
# เรียกใช้คลาส encoder motor (มอเตอร์ฟ้า)
from mbuild.encoder_motor import encoder_motor_class
# เรียกใช้จอยเกม (จอยขาว)
from mbuild import gamepad
# เรียกใช้คำสั่งเกี่ยวกับเวลา ( sleep )
import time

# สร้างคลาส CONTROL สำหรับควบคุมการเคลื่อนที่
class CONTROL:
    def __init__(self):
        # กำหนดมอเตอร์แต่ละล้อ (M3, M6, M4, M5 คือพอร์ตที่เสียบ)
        self.upper_left = encoder_motor_class("M3", "INDEX1")   # ล้อหน้าซ้าย
        self.upper_right = encoder_motor_class("M6", "INDEX1")  # ล้อหน้าขวา
        self.lower_left = encoder_motor_class("M4", "INDEX1")   # ล้อหลังซ้าย
        self.lower_right = encoder_motor_class("M5", "INDEX1")  # ล้อหลังขวา

    # ฟังก์ชันตั้งค่าความเร็วมอเตอร์ 4 ล้อ
    def set_motor_speed(self, ul, ur, ll, lr):
        # ฝั่งขวาต้องใส่เครื่องหมายลบ เพราะมอเตอร์ติดตั้งกลับด้านกับฝั่งซ้าย
        self.upper_left.set_power(-ul)   # ตั้งค่ากำลังล้อหน้าซ้าย
        self.upper_right.set_power(ur)   # ตั้งค่ากำลังล้อหน้าขวา
        self.lower_left.set_power(ll)    # ตั้งค่ากำลังล้อหลังซ้าย
        self.lower_right.set_power(-lr)  # ตั้งค่ากำลังล้อหลังขวา

    # ระบบควบคุมหลัก
    def control_system(self):
        # อ่านค่าจากจอยทางซ้ายแนวนอน (ซ้าย-ขวา)
        lx = gamepad.get_joystick("Lx")
        # อ่านค่าจากจอยทางซ้ายแนวตั้ง(เดินหน้า-ถอยหลัง)
        ly = gamepad.get_joystick("Ly")
        # อ่านค่าจากจอยทางขวาแนวนอน (หมุนตัว)
        rx = gamepad.get_joystick("Rx")

        # สูตรคำนวณล้อ Mecanum
        # แทน ul = ล้อหน้าซ้าย ur = ล้อหน้าขวา ll = ล้อหลังซ้าย lr = ล้อหลังขวา
        # โปรแกรมจะดึงค่าของจอยทั้งหมดและนำมารวมกันเช่น ผู้เล่นเลื่อยปุ่มจอยทางซ้ายแนวนอน ( lx ) จำนวน 10 หน่วย จะได้ค่า lx = 10 ly = 0 rx = 0
        # เมื่อได้ค่าทั้งหมดแล้วจะแทนลงไปไในโค้ดจะได้ 
        # ul = 10 + 0 + 0
        # ur = 10 - 0 - 0
        # ll = 10 - 0 + 0
        # lr = 10 + 0 - 0
        # จะได้ความเร็วล้อดังนี้ ul = 10, ur = 10, ll = 10, lr = 10
        # และนำค่าทั้วหมดนี้ไปใช้งค่าความเร็วไปตั้งค่ามอเตอร์ต่อในบรรทัดที่ 52

        ul = ly + lx + rx   # คำนวณล้อหน้าซ้าย
        ur = ly - lx - rx   # คำนวณล้อหน้าขวา
        ll = ly - lx + rx   # คำนวณล้อหลังซ้าย
        lr = ly + lx - rx   # คำนวณล้อหลังขวา

        # ส่งค่าความเร็วไปตั้งค่ามอเตอร์
        self.set_motor_speed(ul, ur, ll, lr)


# สร้างคลาสหลักของหุ่นยนต์ชื่อ ROBOTICS
class ROBOTICS:
    def __init__(self):
        # movement แทน CONTROL() ที่มาจากคลาสข้างบนเพื่อง่ายต่อการใช้งาน
        self.movement = CONTROL()
        
    # ฟังก์ชันควบคุมโหมดบังคับมือ (manual)
    def handle_manual_stage(self):
        # ดำฟังชั่นที่มากจากในคลาส CONTROL()
        self.movement.control_system()


# สร้างอ็อบเจกต์หุ่นยนต์
robot = ROBOTICS()

# วนลูปทำงานตลอดเวลา
while True:
    robot.handle_manual_stage()  # เรียกควบคุมการเคลื่อนที่
    # หน่วงเวลา 0.01 วินาที ป้องกันเครื่องทำงานหนักเกินไป
    time.sleep(0.01)
