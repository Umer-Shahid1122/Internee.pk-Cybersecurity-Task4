from cryptography.fernet import Fernet
import os

def setup_portal_security():
    # Generate a unique key for the Internee.pk portal
    key = Fernet.generate_key()
    with open("file_vault.key", "wb") as kf:
        kf.write(key)
    print("✅ Security Key Generated: file_vault.key")

def encrypt_for_sharing(filename):
    with open("file_vault.key", "rb") as kf:
        key = kf.read()
    fernet = Fernet(key)
    
    # Read the sample report
    with open(filename, "rb") as f:
        data = f.read()
    
    # Encrypt the data before it leaves the local environment
    encrypted_data = fernet.encrypt(data)
    
    with open(filename + ".enc", "wb") as ef:
        ef.write(encrypted_data)
    print(f"🔒 {filename} encrypted to {filename}.enc (Ready for Cloud)")

if __name__ == "__main__":
    # Create a test report (Requirement: Use sample reports)
    with open("internee_report.txt", "w") as f:
        f.write("CONFIDENTIAL DATA: Access restricted to authorized personnel only.")
    
    setup_portal_security()
    encrypt_for_sharing("internee_report.txt")