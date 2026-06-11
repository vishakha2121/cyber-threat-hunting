import re

def validate_ip(ip: str) -> bool:
    """Validate IP address format"""
    pattern = r'^(\d{1,3}\.){3}\d{1,3}$'
    if not re.match(pattern, ip):
        return False
    
    parts = ip.split('.')
    for part in parts:
        if int(part) > 255:
            return False
    return True

def validate_severity(severity: str) -> bool:
    """Validate severity level"""
    valid_severities = ["low", "medium", "high", "critical", "info"]
    return severity.lower() in valid_severities

def validate_cve_id(cve_id: str) -> bool:
    """Validate CVE ID format"""
    pattern = r'^CVE-\d{4}-\d{4,}$'
    return bool(re.match(pattern, cve_id))

def sanitize_input(text: str) -> str:
    """Sanitize user input"""
    # Remove potentially dangerous characters
    dangerous_chars = [';', '--', '/*', '*/', 'xp_', 'sp_']
    for char in dangerous_chars:
        text = text.replace(char, '')
    return text.strip()