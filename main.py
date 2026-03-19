import qrcode

data = "https://stopify.co/CY8B0L"

qr = qrcode.make(data)


qr.save('chud_qrcode_foid_activity.png')