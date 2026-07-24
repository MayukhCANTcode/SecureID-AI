import re

def extract_fields(ocr_text: str, document_type: str) -> dict:
    """
    Extracts structured fields based on the document type.
    """
    fields = {}
    lines = [line.strip() for line in ocr_text.split('\n') if line.strip()]
    
    if document_type == "Aadhaar Card":
        # Default fields to Not Found
        fields = {
            "Name": "Not Found",
            "DOB": "Not Found",
            "Gender": "Not Found",
            "Aadhaar Number": "Not Found",
            "Address": "Not Found"
        }
        
        for i, line in enumerate(lines):
            # Aadhaar Number: XXXX XXXX XXXX or 12 consecutive digits
            if re.search(r'\b\d{4}\s\d{4}\s\d{4}\b', line):
                match = re.search(r'\b\d{4}\s\d{4}\s\d{4}\b', line)
                fields["Aadhaar Number"] = match.group(0)
            elif re.search(r'\b\d{12}\b', line) and fields["Aadhaar Number"] == "Not Found":
                match = re.search(r'\b\d{12}\b', line)
                num = match.group(0)
                fields["Aadhaar Number"] = f"{num[:4]} {num[4:8]} {num[8:]}"
                
            # DOB: Year of Birth or DOB: DD/MM/YYYY
            if re.search(r'(?:DOB|Date of Birth).*?(\d{2}[/-]\d{2}[/-]\d{4})', line, re.IGNORECASE):
                match = re.search(r'(\d{2}[/-]\d{2}[/-]\d{4})', line)
                fields["DOB"] = match.group(1)
            elif re.search(r'(\d{2}[/-]\d{2}[/-]\d{4})', line) and fields["DOB"] == "Not Found":
                match = re.search(r'(\d{2}[/-]\d{2}[/-]\d{4})', line)
                fields["DOB"] = match.group(1)
            elif re.search(r'Year of Birth.*?\s(\d{4})', line, re.IGNORECASE):
                match = re.search(r'(\d{4})', line)
                fields["DOB"] = f"YOB: {match.group(1)}"
            
            # Gender: MALE or FEMALE
            if re.search(r'\bMALE\b', line, re.IGNORECASE) and not re.search(r'\bFEMALE\b', line, re.IGNORECASE):
                fields["Gender"] = "Male"
            elif re.search(r'\bFEMALE\b', line, re.IGNORECASE):
                fields["Gender"] = "Female"
                
            # Name heuristic: Usually the line directly above DOB/Year of Birth
            if ("DOB" in line.upper() or "YEAR OF BIRTH" in line.upper() or "YOB" in line.upper() or re.search(r'(\d{2}[/-]\d{2}[/-]\d{4})', line)):
                if i > 0 and fields["Name"] == "Not Found":
                    possible_name = lines[i-1]
                    # Filter out government text
                    ignore_texts = ["GOVERNMENT OF INDIA", "GOVT. OF INDIA", "GOVT OF INDIA"]
                    if not any(ign in possible_name.upper() for ign in ignore_texts) and not bool(re.search(r'\d', possible_name)):
                        # Ensure string has valid alphabet characters and reasonable length
                        if 3 <= len(possible_name) <= 50:
                            fields["Name"] = possible_name
                        
            # Address heuristic: Look for keywords like "Address:", "Add:" or "S/O", "W/O", "D/O", "C/O"
            if re.search(r'\b(Address|Add|S/O|D/O|W/O|C/O)\b', line, re.IGNORECASE):
                addr_lines = []
                for j in range(i, len(lines)):
                    addr_lines.append(lines[j])
                    if re.search(r'\b\d{6}\b', lines[j]): # pin code 6 digits ends the address
                        break
                if fields["Address"] == "Not Found" and len(addr_lines) > 0:
                    address_text = ", ".join(addr_lines).strip()
                    # clean up prefix if it's just "Address:"
                    address_text = re.sub(r'^(?i)(Address|Add)[\s:]*', '', address_text)
                    fields["Address"] = address_text
                    
    elif document_type == "PAN Card":
        # Future scope
        pass
    elif document_type == "Passport":
        # Future scope
        pass
    elif document_type == "Driving License":
        # Future scope
        pass
        
    return fields
