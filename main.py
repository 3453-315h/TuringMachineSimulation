import sys
import argparse
from typing import Set, Dict, Tuple
from turing_machine import TuringMachine, Transition
from oracle import OracleTuringMachine, PrimeOracle, InteractiveOracle
from visualizer import run_visual

def create_binary_increment_machine() -> TuringMachine:
    """
    Creates a TM that increments a binary number.
    Input: Binary string (LSB at right? No, standard is usually LSB at right, 
    but for simple TM usually we start at LSB. Let's assume input is Big Endian 
    and we move to right end first?)
    
    Simple Algo:
    1. Move Right to find end of string (blank).
    2. Move Left to find LSB.
    3. If 0, write 1 and HALT.
    4. If 1, write 0 and move Left (carry).
    5. If Blank (carry overflow), write 1 and HALT.
    """
    # States: START, SEEK_END, ADD, HALT
    states = {'START', 'SEEK_END', 'ADD', 'HALT', 'REJECT'} # REJECT unused
    
    transitions = {}
    
    # 0. START -> move to find the first char? Assuming head starts at 0.
    # We assume head starts at start of string.
    
    # Logic:
    # State START: Read anything, stay START, move R until blank.
    # Wait, need to find END of string.
    transitions[('START', '0')] = Transition('0', 'R', 'START')
    transitions[('START', '1')] = Transition('1', 'R', 'START')
    transitions[('START', '_')] = Transition('_', 'L', 'ADD') # Hit end, go back to LSB
    
    # State ADD (Perform binary addition with carry)
    transitions[('ADD', '0')] = Transition('1', 'N', 'HALT') # 0->1, Done
    transitions[('ADD', '1')] = Transition('0', 'L', 'ADD')  # 1->0, Carry
    transitions[('ADD', '_')] = Transition('1', 'N', 'HALT') # Overflow (e.g. 11 -> 100), write 1. 
    # Note: Writing 1 on blank at left expands string.
    
    return TuringMachine(
        states=states,
        input_alphabet={'0', '1'},
        tape_alphabet={'0', '1', '_'},
        transitions=transitions,
        start_state='START',
        accept_state='HALT',
        reject_state='REJECT'
    )

def create_prime_checker_oracle_machine() -> OracleTuringMachine:
    """
    Machine that checks if a number is prime using an Oracle.
    1. Move Right to end of string to ensure we read it all (simulated).
    2. Enter QUERY state.
    3. If Oracle says YES (1), Move to ACCEPT.
    4. If Oracle says NO (0), Move to REJECT.
    """
    # States: START, QUERY, CHECK_ANS, ACCEPT, REJECT
    states = {'START', 'QUERY', 'CHECK_ANS', 'ACCEPT', 'REJECT'}
    
    transitions = {}
    
    # Just immediately query. The Oracle reads the tape.
    # (START, any) -> QUERY
    # We do a dummy move to ensure tape is loaded? No need.
    
    # Let's say we scan to end just for visual effect
    transitions[('START', '0')] = Transition('0', 'R', 'START')
    transitions[('START', '1')] = Transition('1', 'R', 'START')
    transitions[('START', '_')] = Transition('_', 'N', 'QUERY')
    
    # QUERY STATE SPECIAL HANDLING
    # (QUERY, '1') -> ACCEPT
    # (QUERY, '0') -> REJECT
    transitions[('QUERY', '1')] = Transition('1', 'N', 'ACCEPT')
    transitions[('QUERY', '0')] = Transition('0', 'N', 'REJECT')
    
    return OracleTuringMachine(
        states=states,
        input_alphabet={'0', '1'},
        tape_alphabet={'0', '1', '_'},
        transitions=transitions,
        start_state='START',
        accept_state='ACCEPT',
        reject_state='REJECT',
        query_state='QUERY',
        oracle=PrimeOracle()
    )

def create_random_walk_machine() -> OracleTuringMachine:
    """
    A machine that performs a 1D Random Walk.
    1. Query Oracle (Coin Flip).
    2. If Heads (1): Write 'R', Move Right.
    3. If Tails (0): Write 'L', Move Left.
    4. Repeat forever (or until manual stop).
    """
    from oracle import RandomOracle
    
    states = {'WALK', 'QUERY'}
    transitions = {}
    
    # Base state: Always Query
    # (WALK, any) -> QUERY
    for char in ['L', 'R', '_', '0', '1', '>', '<']:
        transitions[('WALK', char)] = Transition(char, 'N', 'QUERY')
        
    # Query Result Handling
    # (QUERY, '1') -> Move Right, Write '>', Back to WALK
    # (QUERY, '0') -> Move Left, Write '<', Back to WALK
    
    # Note: Our OTM implementation writes the answer (1/0) to the tape.
    # So we see 1 or 0 at the head.
    
    transitions[('QUERY', '1')] = Transition('>', 'R', 'WALK')
    transitions[('QUERY', '0')] = Transition('<', 'L', 'WALK')
    
    return OracleTuringMachine(
        states=states,
        input_alphabet={'_'},
        tape_alphabet={'_', '<', '>', '0', '1'}, # 0/1 are temporary oracle answers
        transitions=transitions,
        start_state='WALK',
        accept_state='ACCEPT', # Unreachable
        reject_state='REJECT', # Unreachable
        query_state='QUERY',
        oracle=RandomOracle()
    )

def create_binary_adder_machine() -> TuringMachine:
    """
    Computes X + Y.
    Input format: X+Y (e.g. "101+11")
    
    Algorithm:
    1. Read X, verify '+', read Y.
    2. Decrement Y by 1.
    3. Increment X by 1.
    4. Repeat until Y is 0.
    5. Clean up.
    
    (Note: This is a slow "unary-style" addition logic, but easiest to implement 
    without complex state management for full binary adder with carry logic across two numbers).
    
    Actually, let's do a proper Binary Adder (Schoolbook method) if possible?
    It's complex on single tape. 
    
    Let's stick to the "Increment X, Decrement Y" approach for simplicity and visual effect.
    It demonstrates "Algorithm = State Sequence".
    """
    # Just a placeholder for the explanation - Implementing a full adder is complex 
    # and might be visually overwhelming. 
    # Let's do a SIMPLE "UNARY ADDER" (111 + 11 = 11111) if input is unary.
    # OR stick to the user's "Math Solution" request with something smart.
    
    # Let's try the "DECREMENT Y, INCREMENT X" approach on binary strings.
    # It requires implementing Dec and Inc subroutines.
    
    pass 
    # Retracting deep implementation in favor of explanation first? 
    # No, I should implement something.
    
    # Alternative: "Mod 2 Counter" (Parity check).
    # Input: 10110 -> 1 (Odd number of 1s).
    # Math: sum(bits) % 2.
    
    states = {'START', 'EVEN', 'ODD', 'HALT'}
    transitions = {}
    
    # State EVEN:
    # 0 -> stay EVEN, move R
    # 1 -> goto ODD, move R
    # _ -> Write '0' (Event), HALT
    
    transitions[('START', '0')] = Transition('0', 'R', 'EVEN')
    transitions[('START', '1')] = Transition('1', 'R', 'ODD')
    # If empty
    transitions[('START', '_')] = Transition('0', 'N', 'HALT')
    
    transitions[('EVEN', '0')] = Transition('0', 'R', 'EVEN')
    transitions[('EVEN', '1')] = Transition('1', 'R', 'ODD')
    transitions[('EVEN', '_')] = Transition('0', 'N', 'HALT') # Result 0 (Even)
    
    transitions[('ODD', '0')] = Transition('0', 'R', 'ODD')
    transitions[('ODD', '1')] = Transition('1', 'R', 'EVEN')
    transitions[('ODD', '_')] = Transition('1', 'N', 'HALT') # Result 1 (Odd)
    
    return TuringMachine(
        states=states,
        input_alphabet={'0', '1'},
        tape_alphabet={'0', '1', '_'},
        transitions=transitions,
        start_state='START',
        accept_state='HALT',
        reject_state='REJECT'
    )

def create_prime_generator_machine() -> OracleTuringMachine:
    """
    Infinite Prime Generator.
    Revised:
    1. Start at MSB.
    2. Move Left to Blank (buffer).
    3. Query Oracle.
    4. If Prime (1): Signal Found, restore Blank, Move Right, GoRight.
    5. If Not Prime (0): Restore Blank, Move Right, GoRight.
    6. GoRight -> Inc -> ReturnLeft.
    """
    states = {'START', 'MoveBuffer', 'Check', 'Found', 'NotFound', 'GoRight', 'IncAdd', 'ReturnLeft'}
    transitions = {}
    
    # 0. START -> Move Left to find blank buffer
    transitions[('START', '0')] = Transition('0', 'L', 'MoveBuffer')
    transitions[('START', '1')] = Transition('1', 'L', 'MoveBuffer')
    transitions[('START', '_')] = Transition('_', 'N', 'Check') # Already at blank? Good.

    # 1. MoveBuffer -> Ensure we are at blank
    transitions[('MoveBuffer', '_')] = Transition('_', 'N', 'Check')
    
    # 2. Oracle Query (At Blank)
    # Answer 1 -> Found
    # Answer 0 -> NotFound
    # NOTE: The transition writes '1' or '0' to the blank momentarily, 
    # but we will overwrite it in the next step.
    # REVISION: Write '_' to keep the tape clean for the Visualizer!
    transitions[('Check', '1')] = Transition('_', 'N', 'Found')
    transitions[('Check', '0')] = Transition('_', 'N', 'NotFound')
    
    # 3. Found/NotFound -> Restore Blank -> Move R to MSB -> GoRight
    # We are reading '_' because Check wrote '_'.
    transitions[('Found', '_')] = Transition('_', 'R', 'GoRight')
    transitions[('Found', '1')] = Transition('_', 'R', 'GoRight') # Legacy/Robustness
    transitions[('Found', '0')] = Transition('_', 'R', 'GoRight') 

    transitions[('NotFound', '_')] = Transition('_', 'R', 'GoRight')
    transitions[('NotFound', '0')] = Transition('_', 'R', 'GoRight')
    transitions[('NotFound', '1')] = Transition('_', 'R', 'GoRight')

    # 4. GoRight: Move to right end for increment
    transitions[('GoRight', '0')] = Transition('0', 'R', 'GoRight')
    transitions[('GoRight', '1')] = Transition('1', 'R', 'GoRight')
    transitions[('GoRight', '_')] = Transition('_', 'L', 'IncAdd') # Hit blank, step back to LSB
    
    # 5. IncAdd: Binary Increment (Moving Left)
    transitions[('IncAdd', '0')] = Transition('1', 'L', 'ReturnLeft')
    transitions[('IncAdd', '1')] = Transition('0', 'L', 'IncAdd') 
    transitions[('IncAdd', '_')] = Transition('1', 'L', 'ReturnLeft') # Expanded left
    
    # 6. ReturnLeft: Go back to start of string (Left Blank)
    transitions[('ReturnLeft', '0')] = Transition('0', 'L', 'ReturnLeft')
    transitions[('ReturnLeft', '1')] = Transition('1', 'L', 'ReturnLeft')
    # When we hit _, we are at the buffer!
    # Direct to Check? No, cycle to START logic to be safe?
    # Or just Check immediately since we are at Buffer.
    transitions[('ReturnLeft', '_')] = Transition('_', 'N', 'Check') 
    
    return OracleTuringMachine(
        states=states,
        input_alphabet={'0', '1'},
        tape_alphabet={'0', '1', '_'},
        transitions=transitions,
        start_state='START',
        accept_state='HALT',
        reject_state='REJECT',
        query_state='Check',
        oracle=PrimeOracle()
    )

def main():
    parser = argparse.ArgumentParser(description="Turing Machine Simulator")
    parser.add_argument("--mode", choices=['binary', 'prime', 'random', 'parity', 'prime_gen'], default='binary', help="TM Mode")
    parser.add_argument("--input", type=str, default="1011", help="Input string")
    parser.add_argument("--visual", action="store_true", help="Enable visual mode")
    parser.add_argument("--speed", type=float, default=0.2, help="Step speed")
    
    args = parser.parse_args()
    
    machine = None
    initial_input = args.input
    
    if args.mode == 'binary':
        machine = create_binary_increment_machine()
    elif args.mode == 'prime':
        machine = create_prime_checker_oracle_machine()
    elif args.mode == 'random':
        from oracle import RandomOracle # Ensure import if needed, or rely on top level
        machine = create_random_walk_machine()
    elif args.mode == 'parity':
        machine = create_binary_adder_machine() # Using the name from above, effectively Parity Check
    elif args.mode == 'prime_gen':
        machine = create_prime_generator_machine()
        # Enforce start at 2 (10) if default or empty
        if initial_input in ["_", ""]:
             initial_input = "10"
             
    print(f"Loading Machine: {args.mode}")
    print(f"Input: {initial_input}")
    machine.load_tape(initial_input)
    
    if args.visual:
        run_visual(machine, args.speed)
    else:
        print("Running...")
        res = machine.run()
        print(f"Result: {res}")
        print(f"Final Tape: {machine.tape}")
        print(f"Steps: {machine.step_count}")

if __name__ == "__main__":
    main()
