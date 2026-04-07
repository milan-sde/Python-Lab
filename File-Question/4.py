source_image = "image.jpg"
destination_image = "copy_image.jpg"

with open(source_image, "rb") as f1:
    data = f1.read()

with open(destination_image, "wb") as f2:
    f2.write(data)

print("Image copied successfully.")