# Vulnerable Flask Application - Security Training

**WARNING: This application contains intentional security vulnerabilities and should NEVER be deployed in production or on public networks. Use only in isolated training environments.**

## Setup

```bash
pip install -r requirements.txt
python app.py
```

Access the application at `http://localhost:5000`

## Application Vulnerabilities

### 1. SQL Injection
- **Location**: `/login` endpoint
- **Exploit**: `admin' OR '1'='1' --` as username
- **Impact**: Authentication bypass, data extraction

### 2. Cross-Site Scripting (XSS)
- **Location**: `/search` endpoint
- **Exploit**: `<script>alert('XSS')</script>` in search parameter
- **Impact**: Session hijacking, malicious script execution

### 3. Insecure Direct Object References (IDOR)
- **Location**: `/files/<id>` endpoint
- **Exploit**: Access files by changing ID parameter
- **Impact**: Unauthorized file access

### 4. Command Injection
- **Location**: `/ping` endpoint
- **Exploit**: `localhost; cat /etc/passwd` in host parameter
- **Impact**: Remote code execution

### 5. Weak Authentication
- **Location**: Session management
- **Issue**: Predictable session tokens, no session timeout
- **Impact**: Session hijacking

### 6. Hardcoded Credentials
- **Location**: Throughout application
- **Issue**: AWS keys, database passwords in source code
- **Impact**: Credential exposure

### 7. Insecure File Uploads
- **Location**: `/upload` endpoint
- **Issue**: No file type validation or size limits
- **Impact**: Malicious file upload, RCE

### 8. Information Disclosure
- **Location**: `/admin` endpoint, error messages
- **Issue**: Sensitive data exposure
- **Impact**: Information leakage

### 9. Unvalidated Redirects
- **Location**: `/redirect` endpoint
- **Exploit**: `?url=http://malicious-site.com`
- **Impact**: Phishing attacks

### 10. Plaintext Password Storage
- **Location**: Database initialization
- **Issue**: Passwords stored without hashing
- **Impact**: Credential compromise

## AWS/Infrastructure Vulnerabilities

### Terraform Configuration (`terraform/main.tf`)

1. **Hardcoded AWS Credentials**
   - AWS keys directly in provider configuration

2. **Public S3 Buckets**
   - Bucket allows public read access
   - No access logging or versioning

3. **Overly Permissive IAM Policies**
   - Role has full admin access (`*:*`)

4. **Publicly Accessible Databases**
   - RDS instance accessible from internet
   - Weak password, no encryption

5. **Insecure Security Groups**
   - SSH (port 22) open to 0.0.0.0/0
   - All ports open to internet

6. **Exposed Sensitive Information**
   - Secrets in EC2 user data
   - Sensitive outputs not marked as such

### CloudFormation Template (`cloudformation/vulnerable-stack.yaml`)

1. **Misconfigured CloudFormation Templates**
   - Same vulnerabilities as Terraform
   - Sensitive parameters not using NoEcho
   - Hardcoded default passwords

## Security Testing

Use this application to test:
- Web application scanners (OWASP ZAP, Burp Suite)
- Static code analysis tools
- Infrastructure scanning tools (Checkov, Terrascan)
- AWS security tools (AWS Config, Security Hub)

## Remediation Examples

### SQL Injection Fix
```python
cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
```

### XSS Fix
```python
from markupsafe import escape
template = f'<h2>Search Results for: {escape(query)}</h2>'
```

### Secure File Upload
```python
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg'}
if file and allowed_file(file.filename):
    filename = secure_filename(file.filename)
```

### AWS Security Fixes
- Use IAM roles instead of hardcoded credentials
- Implement least privilege access
- Enable encryption at rest and in transit
- Use private subnets for databases
- Implement proper security group rules
- Use AWS Secrets Manager for sensitive data

## Disclaimer

This application is designed solely for educational and training purposes. The vulnerabilities are intentional and should not be replicated in production systems.
