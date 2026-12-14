# Experiment No: 04
# Title: Design and implement a data processing system to read, parse, and analyze datasets in CSV, ARFF, JSON, and XML formats, evaluate and compare their structural and storage characteristics, extract relevant information from ARFF and XML datasets, and transform CSV data into equivalent JSON and XML representations.

import pandas as pd
import json, os
import xml.etree.ElementTree as ET

csv = pd.read_csv("students.csv")
json_data = json.load(open("students.json"))
arff = open("students.arff").read()
xml_root = ET.parse("students.xml").getroot()

print("CSV:", len(csv), "JSON:", len(json_data), "XML:", len(xml_root))
print("ARFF attributes:", arff.split("@data")[0])
print("JSON names:", [s["Name"] for s in json_data])
print("XML names:", [s.find("Name").text for s in xml_root])

csv.to_json("converted.json", orient="records", indent=2)

root = ET.Element("students")
for row in csv.to_dict("records"):
    s = ET.SubElement(root, "student")
    for k, v in row.items(): ET.SubElement(s, k).text = str(v)
ET.ElementTree(root).write("converted.xml")

for f in ["students.csv","students.arff","students.json","students.xml"]:
    print(f, os.path.getsize(f), "bytes")
