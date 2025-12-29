import time
from typing import Optional
from rich.console import Console
from rich.layout import Layout
from rich.panel import Panel
from rich.text import Text
from rich.live import Live
from rich.table import Table

from turing_machine import TuringMachine

class TVisualizer:
    def __init__(self, machine: TuringMachine, speed: float = 0.5):
        self.machine = machine
        self.console = Console()
        self.speed = speed
        self.layout = Layout()
        self.is_paused = False
        self.found_primes = []

    def generate_tape_view(self) -> Panel:
        if not self.machine.tape.tape:
            content = "[EMPTY]"
        else:
            tape = self.machine.tape
            # Detect Found State
            if self.machine.current_state == 'Found':
                # Decode current number
                try:
                    min_k = min(tape.tape.keys())
                    max_k = max(tape.tape.keys())
                    # Strip blanks usually not needed if range is correct? 
                    # Tape might have blanks if we moved far? 
                    # Naively join only 0s and 1s
                    bin_str = "".join([tape.tape.get(i, "") for i in range(min_k, max_k + 1) if tape.tape.get(i, "") in "01"])
                    val = int(bin_str, 2)
                    if val not in self.found_primes:
                        self.found_primes.append(val)
                except:
                    pass

            min_k = min(min(tape.tape.keys()), tape.head_position - 5)
            max_k = max(max(tape.tape.keys()), tape.head_position + 5)
            
            # Show a window around the head
            window_radius = 10
            start = tape.head_position - window_radius
            end = tape.head_position + window_radius
            
            cells = []
            for i in range(start, end + 1):
                val = tape.tape.get(i, tape.blank_symbol)
                color = "white"
                style = "bold white on black"
                
                if i == tape.head_position:
                    style = "bold black on bright_green"
                    
                cells.append(f"[{style}] {val} [/{style}]")
            
            content = "".join(cells)
            
        return Panel(content, title="[b]Tape[/b]", border_style="blue")
    
    def generate_primes_view(self) -> Panel:
        return Panel(", ".join(map(str, self.found_primes)), title="[b]Found Primes[/b]", border_style="yellow")

    def generate_info_view(self) -> Panel:
        table = Table.grid(padding=1)
        table.add_column(style="cyan", justify="right")
        table.add_column(style="magenta")
        
        table.add_row("State:", self.machine.current_state)
        table.add_row("Step:", str(self.machine.step_count))
        table.add_row("Head Pos:", str(self.machine.tape.head_position))
        
        last_action = "Running..."
        if self.machine.current_state in [self.machine.accept_state, self.machine.reject_state]:
             last_action = f"HALTED ({self.machine.current_state})"
        
        return Panel(table, title="[b]Machine Status[/b]", border_style="green")
        
    def run(self):
        with Live(self.layout, refresh_per_second=10, console=self.console) as live:
            while True:
                self.layout.split_column(
                    Layout(name="tape", size=3),
                    Layout(name="info", size=4),
                    Layout(name="primes")
                )
                self.layout["tape"].update(self.generate_tape_view())
                self.layout["info"].update(self.generate_info_view())
                self.layout["primes"].update(self.generate_primes_view())
                
                # Halt check
                res = self.machine.step()
                if not res:
                     # One last render to show halted state
                    self.layout["tape"].update(self.generate_tape_view())
                    self.layout["info"].update(self.generate_info_view())
                    time.sleep(2) # Show result for a bit
                    break
                
                time.sleep(self.speed)

def run_visual(machine: TuringMachine, speed: float = 0.2):
    viz = TVisualizer(machine, speed)
    viz.run()
