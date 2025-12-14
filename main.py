import time
import os

class TuringMachine:
    def __init__(self, tape_input, initial_state='q0', blank_symbol='B', halt_state='qHalt'):
        self.tape = list(tape_input)  # Konversi input string ke list
        self.head_position = 0        # Head mulai di posisi 0
        self.current_state = initial_state
        self.blank_symbol = blank_symbol
        self.halt_state = halt_state
        self.step_counter = 0
        
        # Definisi Fungsi Transisi (Metode Shifting)
        self.transitions = {
            # q0: Scan awal
            ('q0', '1'): ('1', 'R', 'q0'), # Lewati angka pertama
            ('q0', '0'): ('0', 'R', 'q1'), # Ketemu separator, masuk mode cek
            # q1: Cek Tetangga & Geser
            ('q1', '0'): ('0', 'R', 'q1'), # Jika head di atas 0 setelah swap, geser kanan
            ('q1', '1'): ('0', 'L', 'q2'), # Ketemu angka: Tulis 0 (geser), mundur ke q2
            ('q1', 'B'): ('B', 'L', 'q3'), # Ketemu Blank: Selesai geser, lanjut cleaning
            # q2: Swap Mundur 
            ('q2', '0'): ('1', 'R', 'q1'), # Timpa 0 lama jadi 1, kembali cek tetangga
            # q3: Cleaning 
            ('q3', '0'): ('B', 'S', 'qHalt'), # Hapus 0 jadi Blank, Stop.
        }

    def step(self):
        """Mengeksekusi satu langkah komputasi (Read -> Lookup -> Write/Move)"""
        
        # Expand pita jika head bergerak ke area baru
        if self.head_position < 0:
            self.tape.insert(0, self.blank_symbol)
            self.head_position = 0
        elif self.head_position >= len(self.tape):
            self.tape.append(self.blank_symbol)

        char_under_head = self.tape[self.head_position]
        action = self.transitions.get((self.current_state, char_under_head))

        if action:
            write_char, direction, next_state = action
            
            # Eksekusi transisi
            self.tape[self.head_position] = write_char
            self.current_state = next_state
            
            if direction == 'R': self.head_position += 1
            elif direction == 'L': self.head_position -= 1
            
            self.step_counter += 1
            return True
        else:
            return False 
            
    def render(self):
        """Visualisasi output ke terminal (scrolling log)"""
        tape_display = " | ".join(self.tape)
        pointer_space = " " * (self.head_position * 4 + 1)
        pointer = pointer_space + "^"
        
        print("-" * 60)
        print(f"Langkah: {self.step_counter:<5} | State: {self.current_state}")
        print(f"[ {tape_display} ]")
        print(f"  {pointer}")
        
    def run(self, delay=0.5):
        """Loop utama simulasi"""
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f" SIMULASI UNARY ADDITION (METODE SHIFTING)")
        time.sleep(1)
        self.render() 
        
        while self.current_state != self.halt_state:
            is_running = self.step()
            self.render()
            if not is_running:
                print("\n[!] Error: Transisi tidak ditemukan.")
                break
            time.sleep(delay)
        
        final_tape = "".join(self.tape).replace(self.blank_symbol, "")
        print("\n" + "="*60)
        print(f"Pita Akhir   : {final_tape}")
        print(f"Hasil Desimal: {final_tape.count('1')}")

if __name__ == "__main__":
    tm = TuringMachine("110111", halt_state='qHalt')
    tm.run(delay=0.3)
