import csv
import xml.etree.ElementTree as ET
from xml.dom import minidom

 1. root = ET.Element("eudamed:MdrDeviceRegistration", 
{"xmlns:eudamed": "urn:europe:ec:eudamed:mdr:v1", "xmlns:xsi": "http://www.w3.org/2001/XMLSchema-instance"})

 2. header = ET.SubElement(root, "Header")
ET.SubElement(header, "TemplateVersion").text = "1.0"
ET.SubElement(header, "ManufacturerSrn").text = "TW-MF-000015568" 

 3. mdr_device = ET.SubElement(root, "MdrDevice")
basic_udi_added = False

 4. with open('devices.csv', mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    
    for row in reader:
        if not basic_udi_added:
            basic_box = ET.SubElement(mdr_device, "BasicUdiDi")
            ident = ET.SubElement(basic_box, "Identification")
            ET.SubElement(ident, "Id").text = row['Basic_UDI']
            ET.SubElement(ident, "Type").text = "GS1"
            ET.SubElement(basic_box, "DeviceName").text = row['Device_name']
            ET.SubElement(basic_box, "IsSistemProcedurePackDevice").text = "false"
            ET.SubElement(basic_box, "IsCustomMadeDevice").text = "false"
            ET.SubElement(basic_box, "IsImplantableDevice").text = "false"
            basic_udi_added = True
        
        primary_box = ET.SubElement(mdr_device, "PrimaryUdiDi")
        
        (1) p_ident = ET.SubElement(primary_box, "Identification")
        ET.SubElement(p_ident, "Id").text = row['Primary_UDI']
        ET.SubElement(p_ident, "Type").text = "GS1"
        
        (2) ET.SubElement(primary_box, "CommercialName").text = row['Commercial_name']
        
        (3) ET.SubElement(primary_box, "Model").text = row['Model']
        
        (4) ET.SubElement(primary_box, "RiskClass").text = "Class_IIa"
        ET.SubElement(primary_box, "IsActiveDevice").text = "false"
        ET.SubElement(primary_box, "IsMeasuringFunction").text = "false"
        ET.SubElement(primary_box, "IsSterile").text = "true"

 5. xml_str = ET.tostring(root, encoding='utf-8')
parsed_xml = minidom.parseString(xml_str)
pretty_xml = parsed_xml.toprettyxml(indent="    ")

with open("eudamed_upload_pack.xml", "w", encoding="utf-8") as f: f.write(pretty_xml)

print(" eudamed_upload_pack.xml")