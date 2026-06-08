import markdown
import weasyprint
import pathlib

md_path  = pathlib.Path('C:/socialogy/practice/brief/cp3_regression.md')
pdf_path = pathlib.Path('C:/socialogy/practice/brief/cp3_regression.pdf')
img_dir  = pathlib.Path('C:/socialogy/practice/brief')

md_text  = md_path.read_text(encoding='utf-8')
html_body = markdown.markdown(md_text, extensions=['tables', 'fenced_code'])

css = """
body { font-family: 'Malgun Gothic', sans-serif; font-size: 11pt; margin: 2.5cm; line-height: 1.6; }
h1 { font-size: 16pt; border-bottom: 2px solid #333; padding-bottom: 4px; }
h2 { font-size: 13pt; border-bottom: 1px solid #aaa; margin-top: 1.5em; }
h3, h4 { font-size: 11.5pt; margin-top: 1.2em; }
table { border-collapse: collapse; width: 100%; margin: 1em 0; font-size: 10pt; }
th, td { border: 1px solid #bbb; padding: 5px 8px; }
th { background: #f0f0f0; }
img { max-width: 100%; height: auto; }
code { background: #f5f5f5; padding: 1px 4px; font-size: 10pt; }
pre { background: #f5f5f5; padding: 10px; }
"""

html = (
    '<!DOCTYPE html><html><head><meta charset="utf-8">'
    '<style>' + css + '</style></head><body>'
    + html_body
    + '</body></html>'
)

weasyprint.HTML(string=html, base_url=img_dir.as_uri() + '/').write_pdf(str(pdf_path))
print('저장 완료:', pdf_path)
