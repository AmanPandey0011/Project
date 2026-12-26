import pymupdf

original = pymupdf.open("notes.pdf")
scan = pymupdf.open()

for number in [160, 173]:
    picture = original[number - 1].get_pixmap(dpi=150)
    page = scan.new_page()
    page.insert_image(page.rect, pixmap=picture)

scan.save("scanned.pdf")
print("Created scanned.pdf")