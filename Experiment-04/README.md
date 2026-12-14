# Experiment 04

## Problem Statement
Design and implement a data processing system to read, parse, and analyze datasets in CSV, ARFF, JSON, and XML formats, evaluate and compare their structural and storage characteristics, extract relevant information from ARFF and XML datasets, and transform CSV data into equivalent JSON and XML representations.

## Technology Used
- Python (`pandas`, `json`, `os`, `xml.etree.ElementTree`)

## Required Datasets
The following files are referenced by the program *(not included in the lab manual; place in the same directory as `Program.py`)*:
- `students.csv`
- `students.json`
- `students.arff`
- `students.xml`

Generated output files:
- `converted.json`
- `converted.xml`

## Source Code
See [Program.py](./Program.py).

## How to Run
```bash
python3 Program.py
```

## Expected Outcome
Sample console output shown in the manual:
```text
CSV: 5 JSON: 5 XML: 5
ARFF attributes: @relation students

@attribute ID numeric
@attribute Name string
@attribute Department {CSE,ECE,EEE}
@attribute Marks numeric


JSON names: ['Anu', 'Rahul', 'Sneha', 'Kiran', 'Megha']
XML names: ['Anu', 'Rahul', 'Sneha', 'Kiran', 'Megha']
students.csv 98 bytes
students.arff 216 bytes
students.json 420 bytes
students.xml 518 bytes
```
