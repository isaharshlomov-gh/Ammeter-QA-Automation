Ammeter QA Automation Framework

Overview

A Python-based QA automation framework for testing three ammeter emulators: Greenlee, ENTES, and CIRCUTOR.

The framework provides automated measurement execution, configurable test scenarios, statistical analysis, error handling, JSON reporting, and visualization.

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

Main Features

Automated measurement execution

Configurable test parameters

TCP communication with three emulators

Statistical analysis: Mean, Median, Standard Deviation, Min and Max

Measurement consistency analysis

JSON result reporting

Visualization and graphs

Logging and error handling

Unit testing

Project Structure

The complete implementation is available in the Test_QA_expanded/ directory.

Ammeters/ – Emulator implementations and TCP client

config/ – Configuration files

src/testing/ – QA test framework

src/utils/ – Configuration and utility modules

tests/ – Unit tests

results/ – Sample test results and reports

Exam/ – Original test specification

main.py – Main execution script

requirements.txt – Python dependencies

Requirements

Python 3.10+

Dependencies listed in Test_QA_expanded/requirements.txt

Installation

git clone https://github.com/isaharshlomov-gh/Ammeter-QA-Automation.git
cd Ammeter-QA-Automation/Test_QA_expanded
pip install -r requirements.txt

Execution

python main.py

Running Unit Tests

python -m unittest discover -s tests -v

Results

Test results are saved in JSON format. Logs and visualization files are generated when enabled.

Documentation

See Test_QA_expanded/README.md and Test_QA_expanded/DESIGN_DECISIONS.md for implementation details and design decisions.

Disclaimer

This framework is intended for QA automation, testing, and demonstration purposes. The emulators simulate measurements and do not replace calibrated physical instruments.
