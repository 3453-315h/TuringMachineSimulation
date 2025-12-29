from typing import Dict, Set, Optional, Tuple, List
from dataclasses import dataclass

@dataclass(frozen=True)
class Transition:
    """Represents a transition in a Turing Machine."""
    write_symbol: str
    move_direction: str  # 'L' for Left, 'R' for Right, 'N' for No Move
    next_state: str

class Tape:
    """
    Represents the infinite tape of a Turing Machine.
    The tape is doubly-infinite (extends infinitely in both directions).
    """
    def __init__(self, input_string: str = "", blank_symbol: str = "_"):
        self.tape: Dict[int, str] = {}
        self.blank_symbol = blank_symbol
        self.head_position = 0
        
        # Initialize tape with input string
        for i, char in enumerate(input_string):
            self.tape[i] = char

    def read(self) -> str:
        """Read the symbol at the current head position."""
        return self.tape.get(self.head_position, self.blank_symbol)

    def write(self, symbol: str) -> None:
        """Write a symbol at the current head position."""
        self.tape[self.head_position] = symbol

    def move(self, direction: str) -> None:
        """Move the head one step in the specified direction."""
        if direction == 'L':
            self.head_position -= 1
        elif direction == 'R':
            self.head_position += 1
        elif direction == 'N':
            pass
        else:
            raise ValueError(f"Invalid direction: {direction}")

    def get_content_range(self, start: int, end: int) -> str:
        """Get string representation of tape content within range."""
        return "".join([self.tape.get(i, self.blank_symbol) for i in range(start, end + 1)])

    def __str__(self) -> str:
        if not self.tape:
            return f"[{self.blank_symbol}]"
        
        min_pos = min(self.tape.keys())
        max_pos = max(self.tape.keys())
        # Ensure head is visible
        min_pos = min(min_pos, self.head_position)
        max_pos = max(max_pos, self.head_position)
        
        result = []
        for i in range(min_pos, max_pos + 1):
            if i == self.head_position:
                result.append(f"[{self.tape.get(i, self.blank_symbol)}]")
            else:
                result.append(f" {self.tape.get(i, self.blank_symbol)} ")
        return "".join(result)

class TuringMachine:
    def __init__(
        self,
        states: Set[str],
        input_alphabet: Set[str],
        tape_alphabet: Set[str],
        transitions: Dict[Tuple[str, str], Transition],
        start_state: str,
        accept_state: str,
        reject_state: str,
        blank_symbol: str = "_"
    ):
        self.states = states
        self.input_alphabet = input_alphabet
        self.tape_alphabet = tape_alphabet
        self.transitions = transitions
        self.start_state = start_state
        self.accept_state = accept_state
        self.reject_state = reject_state
        self.blank_symbol = blank_symbol
        
        self.current_state = start_state
        self.tape: Optional[Tape] = None
        self.step_count = 0

    def load_tape(self, input_string: str) -> None:
        self.tape = Tape(input_string, self.blank_symbol)
        self.current_state = self.start_state
        self.step_count = 0

    def step(self) -> bool:
        """
        Execute one step of the Turing Machine.
        Returns True if the machine is still running, False if halted.
        """
        if self.current_state in [self.accept_state, self.reject_state]:
            return False

        if self.tape is None:
            raise RuntimeError("Tape not loaded. Call load_tape() first.")

        current_symbol = self.tape.read()
        key = (self.current_state, current_symbol)

        if key in self.transitions:
            trans = self.transitions[key]
            self.tape.write(trans.write_symbol)
            self.tape.move(trans.move_direction)
            self.current_state = trans.next_state
            self.step_count += 1
            return True
        else:
            # Implicit rejection/halt if no transition defined
            # (Standard TM definition varies; here we denote strictly halting states, 
            # but getting stuck acts like a reject or crash.)
            return False

    def run(self, max_steps: int = 1000) -> str:
        """Run until halt or max_steps."""
        while self.step_count < max_steps:
            if not self.step():
                break
        
        if self.current_state == self.accept_state:
            return "ACCEPTED"
        elif self.current_state == self.reject_state:
            return "REJECTED"
        elif self.step_count >= max_steps:
            return "TIMEOUT"
        else:
            return "HALTED_ABNORMALLY"
