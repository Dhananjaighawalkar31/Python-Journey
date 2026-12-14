class SmartLight:
    def turnOn(self):
        print(f"Smart Light turned On")

    def turnOff(self):
        print(f"Smart Light turned Off")

class SmartFan:
    def turnOn(self):
        print(f"SmartFan turned On")

    def turnOff(self):
        print(f"SmartFan turned Off")

class SmartAC:
    def turnOn(self):
        print(f"SmartAC turned On")

    def turnOff(self):
        print(f"SmartAC turned Off")

smartLight = SmartLight()
smartFan = SmartFan()
smartAC=SmartAC()
def control_device(device):
    device.turnOn()
    device.turnOff()   

control_device(smartLight)     
control_device(smartFan)     
control_device(smartAC)     

print("\n----- List Testing -----")

devices = [smartLight, smartFan, smartAC]

for device in devices:
    control_device(device)
    print("----------------")