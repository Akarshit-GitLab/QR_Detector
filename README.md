# Computer Vision Based QR Code Hijacking and Overlay Protection Tool

This is a Python-based cybersecurity project that detects QR codes using a webcam, checks for possible physical QR overlay attacks, and verifies the scanned URL with a trusted local database.

---

## 📌 Features

* **Real-time QR Code Detection:** Detects and decodes QR codes from a live webcam feed.
* **Overlay Detection:** Uses Canny Edge Detection to identify possible sticker-based QR code tampering.
* **URL Verification:** Compares the scanned URL with a list of trusted merchant URLs stored in a JSON file.
* **Live Status Display:** Shows the security status directly on the video feed.
  * 🟩 **Green:** Trusted QR Code
  * 🟧 **Orange:** URL not found in trusted database
  * 🟥 **Red:** Possible QR overlay detected

---

## 📂 Project Structure

```text
QR_Protection_Tool/
│
├── config.py          # Stores project settings
├── detector.py        # QR analysis and URL verification
├── main.py            # Main program
├── merchant_db.json   # Trusted merchant URLs
├── requirements.txt   # Required Python libraries
└── README.md          # Project documentation