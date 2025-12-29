from abc import ABC, abstractmethod
from typing import Set, Dict, Tuple
from turing_machine import TuringMachine, Tape, Transition

class Oracle(ABC):
    """Abstract base class for an Oracle."""
    @abstractmethod
    def query(self, input_string: str) -> bool:
        """
        Solve the decision problem for the input_string in one step.
        Returns True (1) or False (0).
        """
        pass

class PrimeOracle(Oracle):
    """A concrete example: Computable Oracle for Primality Testing."""
    def query(self, input_string: str) -> bool:
        try:
            # DEBUG
            # print(f"Oracle Query Raw: '{input_string}'")
            if not input_string.strip():
                return False
            clean_str = "".join(c for c in input_string if c in "01")
            if not clean_str:
                return False
                
            n = int(clean_str, 2)
            if n <= 1:
                return False
            if n <= 3:
                return True
            if n % 2 == 0 or n % 3 == 0:
                return False
            i = 5
            while i * i <= n:
                if n % i == 0 or n % (i + 2) == 0:
                    return False
                i += 6
            return True
        except ValueError:
            return False

class RandomOracle(Oracle):
    """An Oracle that returns true randomness (simulated)."""
    import random
    def query(self, input_string: str) -> bool:
        # The input string doesn't matter, it just returns a random bit.
        return self.random.choice([True, False])

class InteractiveOracle(Oracle):
    """An Oracle that asks the user (or another process) for the answer."""
    def query(self, input_string: str) -> bool:
        print(f"\n[ORACLE QUERY] The machine asks: Is '{input_string}' in the language?")
        response = input("Enter Y/N: ").strip().upper()
        return response == 'Y'

class OracleTuringMachine(TuringMachine):
    """
    An Oracle Turing Machine (OTM) has:
    - A standard work tape.
    - An Oracle tape (write-only for machine, read-only for Oracle).
    - A special 'QUERY' state.
    """
    def __init__(
        self,
        states: Set[str],
        input_alphabet: Set[str],
        tape_alphabet: Set[str],
        transitions: Dict[Tuple[str, str], Transition],
        start_state: str,
        accept_state: str,
        reject_state: str,
        query_state: str,
        oracle: Oracle,
        blank_symbol: str = "_"
    ):
        super().__init__(
            states, input_alphabet, tape_alphabet, transitions, 
            start_state, accept_state, reject_state, blank_symbol
        )
        self.query_state = query_state
        self.oracle = oracle
        self.oracle_tape: Optional[Tape] = None

    def load_tape(self, input_string: str) -> None:
        super().load_tape(input_string)
        # Oracle tape starts empty
        self.oracle_tape = Tape("", self.blank_symbol)

    def step(self) -> bool:
        """
        Execute one step. If in QUERY state, perform the oracle query instantaneously.
        """
        if self.current_state in [self.accept_state, self.reject_state]:
            return False

        if self.current_state == self.query_state:
            # ORACLE QUERY LOGIC
            # See comments in previous version for logic derivation.
            # Simplified Single-Tape Implementation:
            # 1. Query = entire non-blank content of the tape.
            # 2. Oracle answers.
            # 3. State -> q_yes or q_no (defined in transition table as key (QUERY_STATE, '1') or '0').
            # 4. Tape content at head is REPLACED by answer (1 or 0) to allow logic to react (optional standard).
            
            # Find data bounds
            if not self.tape.tape:
                query_str = ""
            else:
                min_k = min(self.tape.tape.keys())
                max_k = max(self.tape.tape.keys())
                query_str = self.tape.get_content_range(min_k, max_k).replace(self.blank_symbol, "")

            result = self.oracle.query(query_str)
            
            # Oracle overwrites the tape with the answer?
            # A bit destructive. Let's write the answer at the head position.
            answer_char = "1" if result else "0"
            # self.tape.write(answer_char) <--- REMOVED to prevent corruption. Logic depends on Transition.
            
            # Determine next state
            key = (self.current_state, answer_char)
            
            if key in self.transitions:
                trans = self.transitions[key]
                self.tape.write(trans.write_symbol)
                self.tape.move(trans.move_direction)
                self.current_state = trans.next_state
                self.step_count += 1
                return True
            else:
                return False

        else:
            # Normal Tuple step on WORK TAPE
            return super().step()
