# 📁 Assignment 4: Secure File Sharing Portal (E2EE)

## 📌 Project Overview
This project addresses the critical need for **secure, encrypted file exchanges** between an organization (Internee.pk) and external parties. By combining local **AES-256 encryption** with simulated **Cloud Storage logic**, I have built a portal that ensures data confidentiality both "at rest" and "in transit."

---

## 🚀 How It Works (Step-by-Step)
To test the complete security pipeline, execute the scripts in the following order:

1. **Encryption:** Run `security_logic.py` to generate a master key and turn the plaintext `internee_report.txt` into a scrambled `internee_report.txt.enc`.
2. **Cloud Sync:** Run `secure_portal.py` to simulate the secure upload to the cloud and generate a **10-minute Signed URL** for external sharing.
3. **Decryption:** Run `decrypt_file.py` to simulate the recipient's side, restoring the encrypted data back to `RESTORED_internee_report.txt`.

---

## 🛠️ Implementation Phases

### Phase 1: End-to-End Encryption (E2EE)
Before any file is "uploaded," it must be secured. I utilized the `cryptography` library to implement a "Zero-Trust" local encryption layer.
* **Key Generation:** A unique `file_vault.key` is generated to act as the "Master Key."
* **AES-256 Scrambling:** The plaintext report is converted into an encrypted `.enc` blob.
  ![Encryption Process Proof](Screenshots/1.png)

### Phase 2: Cloud Storage & Access Control
This phase simulates the integration with Google Cloud Storage (GCS). Since direct GCP billing was restricted, I developed a **Cloud Simulator** to execute the same logic used by enterprise providers.
* **Secure Handshake:** The system confirms a secure connection to the "Internee.pk Secure Cloud."
* **Signed URL Generation:** To prevent unauthorized access, the system generates a **V4 Signed URL** with a unique access token and a 10-minute expiration timer.
  ![Cloud Logic and Signed URL](Screenshots/2.png)

### Phase 3: Secure Retrieval & Decryption
This simulates the external party's experience. Using the "Master Key" and the downloaded encrypted file, the recipient restores the original data.
* **Integrity Check:** The system verifies the key before attempting decryption.
* **Data Restoration:** The `.enc` file is successfully decrypted back to its original readable format.
  ![Decryption & Verification](Screenshots/3.png)

---

## 📊 Security Technical Summary
| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Data Security** | AES-256 (Fernet) | End-to-End Encryption (E2EE) |
| **Storage** | Mock GCP Bucket | Secure Cloud-Native Hosting |
| **Access Control** | Signed URLs (UUID) | Least Privilege & Temporary Access |
| **Integrity** | Binary File Handling | Prevention of Data Corruption |

---

## 📂 Repository Structure
The project is managed within a dedicated cybersecurity environment on the `D:` drive.
![Workspace Organization](Screenshots/5.png)

```text
Assignment_04/
├── README.md            # Project Documentation & Guide
├── security_logic.py    # Phase 1: Encryption Engine
├── secure_portal.py     # Phase 2: Cloud & Signed URL Generator
├── decrypt_file.py      # Phase 3: Recipient Decryption Script
├── file_vault.key       # The Secret Master Key (Keep Private!)
├── internee_report.txt  # Plaintext Sample Report
├── internee_report.txt.enc # Encrypted "Blob" for Sharing
└── Screenshots/         # Technical Evidence (1.png, 2.png, 3.png, 5.png)