Module 03 – Web Application Security

Project Overview

This project demonstrates basic web application security testing using OWASP ZAP and Python.

Objective

To identify common web security misconfigurations, implement security headers, and verify improvements through security testing.

Tools Used

- Kali Linux
- OWASP ZAP
- Python 3
- Firefox
- cURL
- Git and GitHub

Local Test Environment

Target URL: "http://127.0.0.1:8000"

Initial Security Findings

1. Content Security Policy (CSP) Header Not Set
2. Missing Anti-clickjacking Header
3. Server Version Information Disclosure
4. X-Content-Type-Options Header Missing

Security Improvements

The following HTTP security headers were configured:

- Content-Security-Policy
- X-Frame-Options
- X-Content-Type-Options
- Referrer-Policy

The Python server version disclosure was also addressed.

Verification

The HTTP response was checked using:

curl -I http://127.0.0.1:8000

The updated response showed the configured security headers and a customized Server header.

Project Structure

module03-web-security/
├── Practical/
│   └── secure_server.py
├── Reports/
│   ├── vulnerability-report.txt
│   └── final-zap-security-report.html
├── screenshots/
└── README.md

Conclusion

This project provided practical experience with web application security testing, identifying security misconfigurations, configuring HTTP security headers, and verifying remediation using OWASP ZAP.

Note: Final ZAP scan findings should be documented based on the exported final scan report.
