import zipfile, sys
from xml.etree import ElementTree as ET

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'


def txt(el):
    s = ''
    for t in el.iter(W + 't'):
        s += t.text or ''
    return s


def main(path):
    z = zipfile.ZipFile(path)
    root = ET.fromstring(z.read('word/document.xml'))
    body = root.find(W + 'body')
    for child in body:
        tag = child.tag.replace(W, '')
        if tag == 'p':
            st = ''
            pPr = child.find(W + 'pPr')
            if pPr is not None:
                ps = pPr.find(W + 'pStyle')
                if ps is not None:
                    st = ps.get(W + 'val') or ''
                if pPr.find(W + 'numPr') is not None:
                    st += '|list'
                ilvl = pPr.find(W + 'numPr/' + W + 'ilvl')
            t = txt(child).strip()
            if t:
                print(('[%s] ' % st if st else '') + t)
        elif tag == 'tbl':
            print('---TABLE---')
            for tr in child.findall(W + 'tr'):
                cells = []
                for tc in tr.findall(W + 'tc'):
                    cells.append(' '.join(txt(pp).strip() for pp in tc.findall(W + 'p')).strip())
                print('| ' + ' | '.join(cells))
            print('---END---')


if __name__ == '__main__':
    main(sys.argv[1])
