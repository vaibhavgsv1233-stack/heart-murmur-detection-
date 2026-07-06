import zipfile
import xml.etree.ElementTree as ET
import sys
import os

def extract_text_from_pptx(pptx_path):
    namespaces = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
                  'p': 'http://schemas.openxmlformats.org/presentationml/2006/main'}
    
    with zipfile.ZipFile(pptx_path, 'r') as archive:
        slide_names = [f for f in archive.namelist() if f.startswith('ppt/slides/slide') and f.endswith('.xml')]
        
        # Sort slides numerically (slide1.xml, slide2.xml, etc.)
        def slide_num(name):
            try:
                return int(name.replace('ppt/slides/slide', '').replace('.xml', ''))
            except:
                return 999
            
        slide_names.sort(key=slide_num)
        
        output = []
        for slide_name in slide_names:
            slide_idx = slide_num(slide_name)
            output.append(f"\n--- Slide {slide_idx} ---\n")
            
            with archive.open(slide_name) as f:
                tree = ET.parse(f)
                root = tree.getroot()
                
                # Extract text from shapes
                for paragraph in root.findall('.//a:p', namespaces):
                    para_text = []
                    for elem in paragraph.findall('.//a:t', namespaces):
                        if elem.text:
                            para_text.append(elem.text)
                    if para_text:
                        output.append("".join(para_text))
                        
    return '\n'.join(output)

if __name__ == '__main__':
    pptx_path = r"C:\Users\WINDOWS 11\Downloads\HeartMurmurDetection_Full.pptx"
    try:
        text = extract_text_from_pptx(pptx_path)
        with open("pptx_content.txt", "w", encoding="utf-8") as out:
            out.write(text)
        print("Successfully extracted text to pptx_content.txt")
    except Exception as e:
        print(f"Error: {e}")
