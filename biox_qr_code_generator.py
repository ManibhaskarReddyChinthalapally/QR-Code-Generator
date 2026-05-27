"""
File Name: biox_qr_code_generator.py
Project: Biox Systems QR Code Generator
Description: This application accepts a URL from the user,
generates a QR code, displays it, and saves it as a PNG image.
"""

import qrcode


def is_valid_url(url):
    """
    Checks whether the entered URL starts with http:// or https://.
    """
    return url.startswith("http://") or url.startswith("https://")


def generate_qr_code(url, file_name="biox_qr_code.png"):
    """
    Generates a QR code from the given URL and saves it as an image file.
    """

    qr_code = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )

    qr_code.add_data(url)
    qr_code.make(fit=True)

    qr_image = qr_code.make_image(
        fill_color="black",
        back_color="white"
    )

    qr_image.save(file_name)
    qr_image.show()

    print(f"QR code generated successfully and saved as {file_name}")


def main():
    """
    Main function that controls the QR code generator application.
    """

    print("Welcome to Biox Systems QR Code Generator")
    print("-----------------------------------------")

    user_url = input("Enter a URL address beginning with http:// or https://: ").strip()

    if not user_url:
        print("Error: URL cannot be empty.")
        return

    if not is_valid_url(user_url):
        print("Error: Please enter a valid URL beginning with http:// or https://.")
        return

    generate_qr_code(user_url)


if __name__ == "__main__":
    main()
