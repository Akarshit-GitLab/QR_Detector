import cv2
import numpy as np
import json
import config

def analyze_for_overlay(image, qr_polygon):
    # Convert image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Detect edges in the image
    edges = cv2.Canny(gray, config.CANNY_LOWER_THRESHOLD, config.CANNY_UPPER_THRESHOLD)

    # Get bounding box of detected QR Code
    pts = np.array(qr_polygon, dtype=np.int32)
    x, y, w, h = cv2.boundingRect(pts)

    # Add some padding around the QR Code
    y_start = max(0, y - config.PADDING_PX)
    y_end = min(image.shape[0], y + h + config.PADDING_PX)
    x_start = max(0, x - config.PADDING_PX)
    x_end = min(image.shape[1], x + w + config.PADDING_PX)

    # Crop only the required area
    cropped_edges = edges[y_start:y_end, x_start:x_end]

    # Count total edge pixels
    edge_score = np.sum(cropped_edges == 255)

    # Check if edge count crosses the limit
    is_anomaly = edge_score > config.EDGE_SCORE_THRESHOLD

    return is_anomaly, edge_score


def verify_url(url):
    # Check whether scanned URL is trusted
    try:
        # Open merchant database
        with open("merchant_db.json", "r") as file:
            database = json.load(file)

            # Get list of authorized URLs
            allowed_list = database.get("authorized_urls", [])

            # Return True if URL is found
            return url in allowed_list

    except FileNotFoundError:
        # Database file not found
        print("CRITICAL ERROR: merchant_db.json file not found!")
        return False