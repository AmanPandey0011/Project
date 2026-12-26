import pymupdf

doc = pymupdf.open()
page = doc.new_page()
page.insert_text((72, 72), "Sharma Stationers\nTOTAL Rs 100", fontsize=16)
doc.save("invoice.pdf")