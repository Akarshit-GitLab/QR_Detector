import cv2
import numpy as np
from pyzbar.pyzbar import decode, ZBarSymbol
import detector

def process_video_feed():
    # Open default webcam
    cap = cv2.VideoCapture(0)

    # Check if camera opened successfully
    if not cap.isOpened():
        print("Error: Could not access the webcam pipeline.")
        return

    print("--- Anti-QR Hijacking System Active ---")
    print("Press 'q' inside the video window to safely exit.")

    while True:
        # Read frame from webcam
        ret, frame = cap.read()

        # Stop if frame is not received
        if not ret:
            print("Failed to grab camera frame.")
            break

        # Detect only QR Codes
        detected_qrs = decode(frame, symbols=[ZBarSymbol.QRCODE])

        # Show message if no QR Code is found
        if not detected_qrs:
            cv2.putText(frame, "STATUS: Scanning for QR Code...", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (240, 0, 0), 2)

        # Check every detected QR Code
        for qr in detected_qrs:

            # Get decoded text from QR Code
            qr_url = qr.data.decode('utf-8')

            # Get corner points of QR Code
            polygon_points = qr.polygon

            if len(polygon_points) == 4:

                # Check if another QR sticker is pasted on top
                is_anomaly, edge_score = detector.analyze_for_overlay(frame, polygon_points)

                # Verify whether URL is present in trusted database
                is_authorized = detector.verify_url(qr_url)

                # Decide security status
                if is_anomaly:
                    status_text = "CRITICAL: Physical Overlay Detected!"
                    color = (0, 0, 255)

                elif not is_authorized:
                    status_text = "WARNING: Untrusted Payment URL!"
                    color = (0, 165, 255)

                else:
                    status_text = "SECURE: Validated Merchant Target"
                    color = (0, 255, 0)

                # Draw border around detected QR Code
                pts = np.array(polygon_points, dtype=np.int32).reshape((-1, 1, 2))
                cv2.polylines(frame, [pts], True, color, 3)

                # Show result on screen
                cv2.putText(frame, status_text, (20, 40),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

                cv2.putText(frame, f"URL: {qr_url[:45]}...", (20, 70),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

                cv2.putText(frame, f"Edge Activity Score: {edge_score}", (20, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

        # Show live camera feed
        cv2.imshow("QR Overlay Protection Utility", frame)

        # Press q to exit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release camera and close all windows
    cap.release()
    cv2.destroyAllWindows()
    print("System turned off safely.")

if __name__ == "__main__":
    process_video_feed()