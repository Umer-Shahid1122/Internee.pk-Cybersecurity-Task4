from cryptography.fernet import Fernet
import os

def decrypt_shared_file(encrypted_filename):
    # 1. Load the secret key that was generated during encryption
    if not os.path.exists("file_vault.key"):
        print("❌ Error: Master Key (file_vault.key) not found!")
        return

    with open("file_vault.key", "rb") as kf:
        key = kf.read()
    
    fernet = Fernet(key)

    # 2. Read the encrypted (scrambled) data
    try:
        with open(encrypted_filename, "rb") as ef:
            encrypted_data = ef.read()
        
        # 3. Decrypt the data back to its original form
        decrypted_data = fernet.decrypt(encrypted_data)

        # 4. Save the restored file
        restored_filename = "RESTORED_" + encrypted_filename.replace(".enc", "")
        with open(restored_filename, "wb") as df:
            df.write(decrypted_data)
        
        print(f"✅ Success! File decrypted.")
        print(f"📂 Original content saved to: {restored_filename}")
        
        # Show a preview of the decrypted content
        print(f"\n📄 Preview of Decrypted Content:\n{decrypted_data.decode()}")

    except Exception as e:
        print(f"❌ Decryption Failed: {e}")

if __name__ == "__main__":
    # Test the decryption of the file we encrypted earlier
    decrypt_shared_file("internee_report.txt.enc")