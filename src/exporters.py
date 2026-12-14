import json
import xml.etree.ElementTree as ET
from abc import ABC, abstractmethod


class Exporter(ABC):
    @abstractmethod
    def export(self, data, file_path):
        pass


class JsonExporter(Exporter):
    def export(self, data, file_path):
        with open(file_path, mode="w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)


class XmlExporter(Exporter):
    def export(self, data, file_path):
        root = ET.Element("reports")
        for report_name, rows in data.items():
            report = ET.SubElement(root, report_name)
            for row in rows:
                room = ET.SubElement(report, "room")
                for key, value in row.items():
                    ET.SubElement(room, key).text = str(value)

        tree = ET.ElementTree(root)
        ET.indent(tree)
        tree.write(file_path, encoding="utf-8", xml_declaration=True)
