# Turing Machine Simulation

A Python implementation of **Turing Machines (TM)** and **Oracle Turing Machines (OTM)**, complete with a terminal-based visualizer.

This project was built to explore the theoretical foundations of computation, including:

* **Deterministic Turing Machines** (standard binary manipulation).
* **Oracle Machines** (querying a "black box" computational step).
* **Probabilistic Machines** (Random Walks).
* **Infinite Computation** (Generating Primes).

## Features

* **Rich Terminal UI**: Live visualization of the tape, head movement, and machine state using `rich`.
* **Modular Design**: extensible `TuringMachine` and `OracleTuringMachine` classes.
* **5 Built-in Modes**: From simple binary addition to infinite prime generation.

## Installation

1. Clone the repository.
2. Install dependencies:

```bash
pip install rich
```

## Usage

Run the `main.py` script with the desired mode. Add `--visual` to see the animation.

### 1. Binary Incrementer

Increments a binary number by 1.

```bash
python main.py --mode binary --input 1011 --visual
```

*Output: `1100`*

### 2. Prime Checker (Oracle)

Uses a `PrimeOracle` to check if the input number is prime.

```bash
python main.py --mode prime --input 101 --visual
```

*Output: `ACCEPTED` (5 is prime).*

### 3. Random Walk (Probabilistic)

A machine that flips a coin (queries a `RandomOracle`) to move Left or Right.

```bash
python main.py --mode random --input _ --visual
```

*Output: A random sequence like `> < > > <`.*

### 4. Parity Checker

Checks if a number is Odd (ends in 1). Shows how to solve decision problems.

```bash
python main.py --mode parity --input 11011 --visual
```

*Output: `1` (True).*

### 5. Infinite Prime Generator

A machine that loops forever, counting up and finding prime numbers.

```bash
python main.py --mode prime_gen --speed 0.05 --visual
```

*Output: Finds `3, 5, 7, 11...` and logs them in a side panel.*

---

## File Structure

* `main.py`: CLI entry point and machine definitions.
* `turing_machine.py`: Core `TuringMachine` and `Tape` classes.
* `oracle.py`: `OracleTuringMachine` and concrete `Oracle` implementations.
* `visualizer.py`: The UI logic using `rich`.

## Theoretical Notes

* **Oracles**: The `PrimeOracle` simulates a "step" that is instant for the machine but computationally expensive in reality. It demonstrates how OTMs can "solve" problems if given a powerful enough black box.
* **Halting**: The standard machines halting on valid input. The `prime_gen` machine is designed *not* to halt, effectively enumerating a recursively enumerable set.
