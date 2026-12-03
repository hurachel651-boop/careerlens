"""Export Markdown through installed Markdown/ReportLab packages; no automatic installation."""
import argparse
import html
import json
from pathlib import Path
import tempfile
import re


def export(source, destination, formats):
    content = Path(source).read_text(encoding='utf-8')
    destination = Path(destination).expanduser().resolve()
    destination.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix='careerlens-', dir=destination))
    (folder / 'report.md').write_text(content, encoding='utf-8')
    warnings = []
    if 'html' in formats:
        try:
            import markdown
            # Raw HTML is escaped before conversion; links only become active via Markdown.
            body = markdown.markdown(html.escape(content), extensions=['tables'])
            page = '<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src &#39;none&#39;; style-src &#39;unsafe-inline&#39;"><title>CareerLens</title><style>body{max-width:960px;margin:40px auto;padding:0 24px;font-family:system-ui;line-height:1.8;color:#243047}h1,h2,h3{color:#1a237e}em{font-size:.85em;color:#64748b}table{border-collapse:collapse;width:100%}td,th{border:1px solid #ccd2dd;padding:8px;vertical-align:top}p,td,a{overflow-wrap:anywhere}img{display:none}</style><main>' + body + '</main></html>'
            (folder / 'report.html').write_text(page, encoding='utf-8')
        except ImportError:
            warnings.append('HTML requires the Python Markdown package; Markdown preserved.')
    if 'pdf' in formats:
        try:
            from reportlab.pdfbase import pdfmetrics
            from reportlab.pdfbase.cidfonts import UnicodeCIDFont
            from reportlab.lib.styles import ParagraphStyle
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
            from reportlab.lib.pagesizes import A4
            from reportlab.pdfbase.ttfonts import TTFont
            font_path = Path('/Library/Fonts/Arial Unicode.ttf')
            if font_path.exists():
                pdfmetrics.registerFont(TTFont('CareerLensCJK', str(font_path)))
                font_name = 'CareerLensCJK'
            else:
                pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
                font_name = 'STSong-Light'
            style = ParagraphStyle('body', fontName=font_name, fontSize=10, leading=16, wordWrap='CJK')
            def paragraph(value):
                value = html.escape(value)
                value = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', value)
                value = re.sub(r'\*([^*]+)\*', r'<font size="8" color="#64748b"><i>\1</i></font>', value)
                return Paragraph(value, style)
            story = []
            lines = content.splitlines()
            i = 0
            while i < len(lines):
                line = lines[i].strip()
                if line.startswith('|'):
                    rows = []
                    while i < len(lines) and lines[i].strip().startswith('|'):
                        cells = [cell.strip() for cell in lines[i].strip().strip('|').split('|')]
                        if not all(re.fullmatch(r':?-+:?', cell) for cell in cells):
                            rows.append(cells)
                        i += 1
                    if rows:
                        width = max(map(len, rows))
                        rows = [[paragraph(cell) for cell in row + [''] * (width-len(row))] for row in rows]
                        table = Table(rows, colWidths=[(A4[0]-90)/width]*width, repeatRows=1, splitInRow=1)
                        table.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.4,'#ccd2dd'),('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),'#edf0fa'),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
                        story.extend([table, Spacer(1,8)])
                    continue
                if line.startswith('#'):
                    heading = ParagraphStyle('heading', parent=style, fontSize=15 if line.startswith('# ') else 12, leading=20, spaceBefore=12, spaceAfter=8, keepWithNext=True, textColor='#1a237e')
                    story.append(Paragraph(html.escape(line.lstrip('#').strip()), heading))
                elif line:
                    story.append(paragraph(line))
                else:
                    story.append(Spacer(1, 8))
                i += 1
            SimpleDocTemplate(str(folder / 'report.pdf'), pagesize=A4, rightMargin=45,leftMargin=45,topMargin=45,bottomMargin=45).build(story)
        except Exception as error:
            (folder / 'report.pdf').unlink(missing_ok=True)
            warnings.append('PDF failed; Markdown preserved: ' + str(error))
    return folder, warnings


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--formats', nargs='+', choices=['markdown','html','pdf'], default=['markdown'])
    args = parser.parse_args()
    folder, warnings = export(args.source,args.output_dir,args.formats)
    print(json.dumps({'directory':str(folder),'files':[str(p) for p in sorted(folder.iterdir())],'warnings':warnings},ensure_ascii=False))
