
from pylogix import PLC
import time

# PLC Communication Class
class SimplePLC:
    def __init__(self, ip_address, slot=0):
        self.plc = PLC()
        self.plc.IPAddress = ip_address
        self.plc.ProcessorSlot = slot
    
    def write(self, tag, value):
        return self.plc.Write(tag, value)

    def read(self, tag):
        return self.plc.Read(tag)
    
    def close(self):
        if hasattr(self, 'plc'):
            self.plc.Close()

    
  
    
if __name__=="__main__": 

    plc = SimplePLC('192.168.1.131', slot=0)
    PLC_TAG ='M1908_IG_DETECT_INPUT'
    
    # Check initial value and reset to 0
    value = plc.read(PLC_TAG)
    print(f"Initial value: {value}")
    
    # Reset to 0 first (to ensure we can detect the change)
    plc.write(PLC_TAG, 0)
    time.sleep(0.1)  # Short delay to ensure write completes
    
    # Verify reset worked
    reset_check = plc.read(PLC_TAG)
    print(f"After reset to 0: {reset_check}")
    
    # Record start time for signal transmission
    start_time = time.time()
    print(f"Signal transmission started: {time.strftime('%H:%M:%S', time.localtime(start_time))}")
    
    # Write to PLC
    plc.write(PLC_TAG, 1)
    
    # Signal arrival confirmation (polling)
    poll_start_time = time.time()
    max_wait_time = 10.0  # Maximum 10 seconds wait
    
    while True:
        result = plc.read(PLC_TAG)
        # Check if signal arrived correctly (check if value is 1)
        if result and hasattr(result, 'Value') and result.Value == 1:
            arrival_time = time.time()
            time_delay = arrival_time - start_time
            poll_time = arrival_time - poll_start_time
            print(f"✓ Signal arrival confirmed!")
            print(f"  - Transmission → Arrival: {time_delay:.3f} seconds")
            print(f"  - Arrival time: {time.strftime('%H:%M:%S', time.localtime(arrival_time))}")
            break
        else:
            # Timeout check
            elapsed = time.time() - poll_start_time
            if elapsed > max_wait_time:
                print(f"✗ Timeout: No signal arrival for {max_wait_time} seconds")
                break
        time.sleep(0.1)  # Polling at 100ms intervals
    
    # Reset to 0 after test is complete
    print(f"\nTest complete. Resetting to 0...")
    plc.write(PLC_TAG, 0)
    time.sleep(0.1)
    
    # Verify reset
    final_check = plc.read(PLC_TAG)
    print(f"Final value after reset: {final_check}")
    
    plc.close()
