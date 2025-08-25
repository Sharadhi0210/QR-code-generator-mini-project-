import qrcode

image_url = " https://drive.google.com/file/d/15VH9RY0XAbLXDq6yX4O8qaGbU9tyokFR/view?usp=drivesdk.jpg" # Replace with your actual image URL

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10, # How many pixels each "box" (module) of the QR code is.
    border=4,    # How many boxes thick the border around the QR code is. (Min 4 for spec compliance)
)
# Add the data (your image URL)
qr.add_data(image_url)
qr.make(fit=True) # Ensures all data is fitted into the smallest possible QR code version.

# Create an image from the QR code instance
img = qr.make_image(fill_color="black", back_color="white")

# Save the image
img_filename = "image_url_qr_code.png"
img.save(img_filename)

print(f"QR code for image URL saved as '{img_filename}'")
print(f"Scan this QR code to view: {image_url}")