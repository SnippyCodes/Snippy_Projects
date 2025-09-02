import qrcode
link = (input("Enter your URL which is to be converted:-"))
qr = qrcode.QRCode(version=5, border=5, box_size=5)
 #The version parameter is an integer from 1 to 40 that controls the size of the QR code.
 #The box_size parameter controls how many pixels each “box” of the QR code is.
 #The border parameter controls how many boxes thick the border should be.
qr.add_data(link) 
#Add_Data is used to add link to your QR code
qr.make(link)
#Used to make QR code
qr.make()
img = qr.make_image()
img.save("YourQR.png")



