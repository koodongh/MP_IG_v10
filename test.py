
from pylogix import PLC
import time
# PLC 통신 클래스
class SimplePLC:
    def __init__(self, ip_address, slot=0):
        self.plc = PLC()
        self.plc.IPAddress = ip_address
        self.plc.ProcessorSlot = slot
    
    def write(self, tag, value):
        return self.plc.Write(tag, value)

    def read(self,tag):
        return self.plc.Read(tag)
    
    def close(self):
        if hasattr(self, 'plc'):
            self.plc.Close()

    
  
    
if __name__=="__main__": 

    plc = SimplePLC('192.168.1.131', slot=0)
    PLC_TAG ='M1908_IG_DETECT_INPUT'

    value = plc.read(PLC_TAG)
    print(value)

    current_time = time.time()
    plc.write(PLC_TAG, 1)
    time_delay = time.time() - current_time
    print(f'time_delay: {time_delay}')
    plc.close()
