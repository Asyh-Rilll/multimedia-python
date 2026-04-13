from PIL import Image

# Memuat gambar
image = Image.open('image/image.jpg')

# Menyimpan gambar
image.save('image/iresult.jpg')

#Cropping
cropped_image = image.crop((10, 10, 200, 200))
cropped_image.save('image/cropped_result.jpg')

#Resizing
resized_image = cropped_image.resize((100, 100))
resized_image.save('image/resized_result.jpg')

from PIL import ImageFilter

#Filltering
filtered_image = resized_image.filter(ImageFilter.BLUR)
filtered_image.save('image/filtered_result.jpg')
