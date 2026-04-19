import qrcode
qr = qrcode.QRCode(
    version=None,  # auto size
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=10,
    border=4
)

contact = """BEGIN:VCARD
VERSION:3.0
FN:Patrick Bateman
ORG:Pierce & Pierce
TEL:+2125556342
EMAIL:videotapes@example.com
END:VCARD"""

qr.add_data(contact)
qr.make(fit=True)

img = qr.make_image(back_color=(0, 0, 0), fill_color=(255, 0, 0))
img.save("video_qr.png")
img.show()