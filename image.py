from PIL import Image

file = input("Enter image filename: ")
img = Image.open(file)
w, h = map(int, input("Enter width height: ").split())
img = img.resize((w, h))
img.save("resized_" + file)
print("✅ Image saved as resized_" + file)
