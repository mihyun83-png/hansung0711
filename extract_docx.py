import zipfile
import xml.etree.ElementTree as ET
import os

docx_path = r'c:\Users\mari\Desktop\antigravity-web-project\docs\antigravity_vibe_coding_app_scenario.docx'
out_path = r'c:\Users\mari\Desktop\antigravity-web-project\docs_extracted_text.txt'

try:
    with zipfile.ZipFile(docx_path) as z:
        xml_content = z.read('word/document.xml')
        root = ET.fromstring(xml_content)
        
        # XML namespace
        ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        
        paragraphs = []
        # Find all paragraphs and join their text runs
        for paragraph in root.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'):
            texts = [node.text for node in paragraph.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t') if node.text]
            if texts:
                paragraphs.append("".join(texts))
            else:
                paragraphs.append("")
                
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write("\n".join(paragraphs))
            
        print("Success extracting to", out_path)
except Exception as e:
    print("Error:", e)
