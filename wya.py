import qrcode
qr = qrcode.QRCode(
    version=None,  # auto size
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=10,
    border=4
)

qr.add_data("https://maps.google.com/?q=32.500036,-116.929268")
qr.make(fit=True)

img = qr.make_image(back_color=(255, 255, 255), fill_color=(150,75,0))
img.save("video_qr.png")
img.show()