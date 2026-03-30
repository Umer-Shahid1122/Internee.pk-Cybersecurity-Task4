import time
import uuid

def cloud_upload_simulation(encrypted_file):
    print(f"📡 Connecting to Internee.pk Secure Cloud...")
    time.sleep(1.5)
    print(f"🚀 Uploading {encrypted_file} to Encrypted Bucket...")
    time.sleep(1)
    print(f"✅ Secure Storage Confirmed.")

def generate_signed_url(file_name):
    # This creates a 'Mock' Signed URL structure
    # It mimics exactly how GCP/AWS URLs look
    base_url = "https://storage.internee.pk/secure-vault/"
    unique_token = uuid.uuid4().hex # A secure, random ID
    expiry_time = int(time.time()) + 600 # Valid for 10 minutes
    
    signed_link = f"{base_url}{file_name}?access_token={unique_token}&expires={expiry_time}"
    
    print("\n" + "="*40)
    print("🛡️ INTERNEE.PK SECURE FILE SHARING")
    print("="*40)
    print(f"FILE: {file_name}")
    print(f"LINK: {signed_link}")
    print("VALIDITY: 10 Minutes")
    print("="*40 + "\n")

if __name__ == "__main__":
    # Simulate the process
    cloud_upload_simulation("internee_report.txt.enc")
    generate_signed_url("internee_report.txt.enc")