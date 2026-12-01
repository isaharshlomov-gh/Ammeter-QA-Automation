Overview

A Python-based QA automation framework for testing three ammeter emulators: Greenlee, ENTES, and CIRCUTOR.

The framework supports automated measurement execution, configurable test scenarios, statistical analysis, result reporting, and visualization.

Supported Ammeters

Ammeter

Port

Measurement Method

Greenlee

5000

Ohm's Law (I = V / R)

ENTES

5001

Hall Effect (I = B × K)

CIRCUTOR

5002

Rogowski Coil Integration

Features

Automated measurement execution

Configurable test parameters

Multiple ammeter emulator support

Statistical analysis (Mean, Median, Standard Deviation, Min, Max)

Measurement consistency analysis

JSON result reporting

Graph generation and visualization

Logging and error handling

Unit testing

Project Structure

Test_QA_expanded/
├── Ammeters/
├── config/
├── Exam/
├── examples/
├── results/
├── src/
├── tests/
├── main.py
├── requirements.txt
├── README.md
└── DESIGN_DECISIONS.md

Requirements

Python 3.10+

Required packages listed in requirements.txt

Installation

Clone the repository:

git clone https://github.com/isaharshlomov-gh/Ammeter-QA-Automation.git

Install dependencies:

pip install -r Test_QA_expanded/requirements.txt

Execution

Navigate to the project directory:

cd Test_QA_expanded

Run the framework:

python main.py

Unit Tests

Run the unit tests:

python -m pytest tests/

Results

Test execution results, logs, JSON reports, and generated visualizations are stored in the results directory.

Documentation

Detailed test specifications and design decisions are available in the project documentation.

Disclaimer

This framework is intended for QA automation, testing, and demonstration purposes.