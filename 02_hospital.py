import threading
import time
import os

class PatientService(threading.Thread):
    def __init__(self, patient, department, duration):
        super().__init__(name=department)
        self.patient = patient
        self.duration = duration

    def run(self):
        print(f'{self.name} started treating {self.patient}')
        print(f'Process ID: {os.getpid()}')
        time.sleep(self.duration)
        print(f'{self.patient} completed {self.name}')

def main():
    patients = [('Ali','Blood Test',3),('Sara','X-Ray',4),('Ahmed','ECG',2),('Ayesha','Consultation',3)]
    threads = []
    start = time.time()
    for patient, department, duration in patients:
        t = PatientService(patient, department, duration)
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    print('All patients processed!')
    print(f'Time: {time.time()-start:.2f}s')

if __name__ == '__main__':
    main()
