import qrcode

url = "https://www.reddit.com/r/LobotomyCorp/comments/1sfy8c6/how_it_feels_training_that_one_nugget_all_workday/"

qr = qrcode.QRCode(
    version=None,  # auto size
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=10,
    border=4
)

qr.add_data(url)
qr.make(fit=True)

img = qr.make_image(back_color=(0, 0, 0), fill_color=(0, 0, 255))
img.save("video_qr.png")
img.show()