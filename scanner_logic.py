import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time
import re

# Disable SSL warnings for testing
requests.packages.urllib3.disable_warnings(requests.packages.urllib3.exceptions.InsecureRequestWarning)

# --- GLOBAL HEADER: Pretend to be a real Chrome browser ---
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def get_payloads():
    """Returns payloads for SQLi and XSS."""
    return {
        "SQLi": [
            "' OR '1'='1",
            "' OR '1'='1' -- ",
            "' OR 1=1--",
            "' UNION SELECT NULL--",
        ],
        "XSS": [
            "<script>alert('XSS')</script>",
            "<img src=x onerror=alert('XSS')>",
            "\"><script>alert('XSS')</script>",
        ]
    }

def get_forms(url):
    """Extracts all forms from a given URL."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10, verify=False)
        soup = BeautifulSoup(response.content, "html.parser")
        return soup.find_all("form")
    except Exception:
        return []

def extract_form_details(form):
    """Extracts action, method, and input names from a form."""
    action = form.get("action")
    method = form.get("method", "get").lower()
    inputs = []

    for input_tag in form.find_all("input"):
        input_name = input_tag.get("name")
        input_type = input_tag.get("type", "text")
        if input_name and input_type not in ["submit", "reset", "button", "image"]:
            inputs.append(input_name)
    
    for textarea in form.find_all("textarea"):
        name = textarea.get("name")
        if name:
            inputs.append(name)
            
    return action, method, inputs

def scan_form(url, form, payloads, logs):
    """Scans a single form, appends findings to logs list."""
    action, method, inputs = extract_form_details(form)
    target_url = urljoin(url, action)
    
    if not target_url.startswith("http"):
        target_url = urljoin(url, target_url)

    logs.append(f"[*] Testing: {target_url} (Method: {method.upper()})")
    
    for vuln_type, payload_list in payloads.items():
        for payload in payload_list:
            data = {}
            for input_name in inputs:
                data[input_name] = payload

            try:
                # --- HEADERS ARE NOW DEFINED HERE (and globally) ---
                if method == "post":
                    res = requests.post(target_url, data=data, headers=HEADERS, timeout=10, verify=False)
                else:
                    res = requests.get(target_url, params=data, headers=HEADERS, timeout=10, verify=False)
                
                content = res.text.lower()
                
                # SQLi Error Detection
                sql_errors = [
                    "mysql_fetch", "sql syntax", "ora-", "microsoft ole db", 
                    "unclosed quotation mark", "you have an error in your sql",
                    "mysql_num_rows", "warning: mysql"
                ]
                if any(error in content for error in sql_errors):
                    logs.append(f"    [!] SQLi FOUND! Payload: {payload}")
                    return True

                # XSS Reflection Detection
                if vuln_type == "XSS" and payload.lower() in content:
                    logs.append(f"    [!] XSS FOUND! Payload: {payload}")
                    return True

            except Exception:
                pass
    return False

def get_internal_links(base_url, current_url, scanned_set):
    """Finds internal links on a page."""
    try:
        response = requests.get(current_url, headers=HEADERS, timeout=10, verify=False)
        soup = BeautifulSoup(response.content, "html.parser")
        links = set()
        for anchor in soup.find_all("a", href=True):
            href = anchor["href"]
            full_url = urljoin(current_url, href)
            if base_url in full_url and full_url not in scanned_set:
                full_url = full_url.split('#')[0]
                if not full_url.endswith(('.jpg', '.png', '.pdf', '.css', '.js')):
                    links.add(full_url)
        return links
    except:
        return set()

def run_scan(target_url):
    """Main function that runs the scanner and returns logs."""
    logs = []
    logs.append(f"[+] Starting scan on: {target_url}")
    logs.append("[+] Crawling pages (limited to 5 for performance)...\n")
    
    scanned_urls = set()
    to_visit = [target_url]
    payloads = get_payloads()
    vulnerabilities_found = False

    while to_visit and len(scanned_urls) < 5:
        current_url = to_visit.pop(0)
        if current_url in scanned_urls:
            continue
        scanned_urls.add(current_url)
        
        logs.append(f"\n[>] Crawling: {current_url}")
        
        forms = get_forms(current_url)
        if forms:
            logs.append(f"[+] Found {len(forms)} forms.")
            for form in forms:
                if scan_form(current_url, form, payloads, logs):
                    vulnerabilities_found = True
        else:
            logs.append("[-] No forms found.")
        
        # Get new links
        new_links = get_internal_links(target_url, current_url, scanned_urls)
        for link in new_links:
            if link not in scanned_urls and link not in to_visit:
                to_visit.append(link)
        
        time.sleep(1)  # Be polite to the server

    logs.append(f"\n[+] Scan Complete! Pages checked: {len(scanned_urls)}")
    if vulnerabilities_found:
        logs.append("[ALERT] Potential vulnerabilities were detected! Check logs above.")
    else:
        logs.append("[SAFE] No basic vulnerabilities detected on these pages.")
    
    return logs