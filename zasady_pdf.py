from htmltopdf import save_html_as_pdf

# 0.html (guidance for guests) is printed separately from the missal pages.
if __name__ == "__main__":
    save_html_as_pdf("0.html", "zasady.pdf")
