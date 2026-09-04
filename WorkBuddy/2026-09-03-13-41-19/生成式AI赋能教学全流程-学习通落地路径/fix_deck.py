# -*- coding: utf-8 -*-
"""重建 pptx 的备注体系 + 删除混入空页。

问题：slidep 生成的 pptx 中 (1) 混入了 3 页携带「威科智云」残留内容的外来空页；
(2) slide 部件缺少 notesSlide 关系，notesMaster 的 spTree 为空，
导致演讲者备注无法写入、PowerPoint 也可能提示修复。

方案：分两阶段。
阶段A：用 python-pptx 删除属于本 deck 之外的页并另存为临时文件。
阶段B：用 zipfile 直接重建 notesMaster 占位符 + 每页 notesSlide + 关系 + Content_Types。
"""
import json
import os
import re
import zipfile

from pptx import Presentation

BASE = os.path.dirname(os.path.abspath(__file__))
PPTX = os.path.join(BASE, '生成式AI赋能教学全流程-学习通落地路径.pptx')
TMP = os.path.join(BASE, '_tmp.pptx')
NOTES = os.path.join(BASE, 'notes.json')

NS_DECL = ('xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
           'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
           'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')

RT_SLIDE = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide'
RT_NOTES_SLIDE = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesSlide'
RT_NOTES_MASTER = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesMaster'

EXPECTED = [
    '生成式 AI 赋能教育教学创新',
    '一条主线：课前 · 课中 · 课后 · 学情',
    '课前 · 备课：从「写教案」到「审教案」',
    '课中 · 授课与互动：让数据替你看见课堂',
    '课后 · 巩固：三件事交给 AI，教师只做判断',
    '学情画像：分层之后，给每人一条路',
    '数据回流：课后数据决定下一堂课讲什么',
    '三道边界：AI 能做的与不能做的',
    '四周上手：从一份教案开始',
    'AI 是助教，教师是掌舵者',
]


def first_text(slide):
    for sh in slide.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            return sh.text_frame.text.strip().split('\n')[0].strip()
    return ''


def escape_xml(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def para_xml(text):
    return ('<a:p><a:r><a:rPr lang="zh-CN" altLang="en-US" dirty="0"/>'
            '<a:t>%s</a:t></a:r></a:p>' % escape_xml(text))


def notes_slide_xml(sp_id, text):
    paras = ''.join(para_xml(line) for line in text.split('\n'))
    body_inner = '<a:bodyPr/><a:lstStyle/>' + paras
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<p:notes %s><p:cSld><p:spTree>'
        '<p:nvGrpSpPr><p:cNvPr id="%d" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
        '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/>'
        '<a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
        '<p:sp><p:nvSpPr><p:cNvPr id="%d" name="幻灯片图像占位符 1"/>'
        '<p:cNvSpPr/><p:nvPr><p:ph type="sldImg"/></p:nvPr></p:nvSpPr>'
        '<p:spPr/><p:txBody><a:bodyPr/><a:p/></p:txBody></p:sp>'
        '<p:sp><p:nvSpPr><p:cNvPr id="%d" name="备注占位符 2"/>'
        '<p:cNvSpPr/><p:nvPr><p:ph type="body" idx="1"/></p:nvPr></p:nvSpPr>'
        '<p:spPr/><p:txBody>%s</p:txBody></p:sp>'
        '<p:sp><p:nvSpPr><p:cNvPr id="%d" name="灯片编号占位符 3"/>'
        '<p:cNvSpPr/><p:nvPr><p:ph type="sldNum" sz="quarter" idx="5"/></p:nvPr></p:nvSpPr>'
        '<p:spPr/><p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:pPr/><a:endParaRPr lang="zh-CN"'
        ' altLang="en-US" dirty="0"/></a:p></p:txBody></p:sp></p:spTree></p:cSld>'
        '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:notes>'
    ) % (NS_DECL, sp_id, sp_id + 1, sp_id + 2, body_inner, sp_id + 3)


def notes_slide_rels_xml(slide_target):
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId0" Type="%s" Target="%s" />'
        '<Relationship Id="rId1" Type="%s" Target="../notesMasters/notesMaster1.xml" />'
        '</Relationships>'
    ) % (RT_SLIDE, slide_target, RT_NOTES_MASTER)


def main():
    # ---------- 阶段A：删除混入页 ----------
    prs = Presentation(PPTX)
    sldIdLst = prs.slides._sldIdLst
    entries = list(sldIdLst)
    for idx in range(len(entries) - 1, -1, -1):
        if first_text(prs.slides[idx]) not in EXPECTED:
            prs.part.drop_rel(entries[idx].rId)
            sldIdLst.remove(entries[idx])
            print('删除混入页 index=%d' % idx)

    slide_files = []
    for slide in prs.slides:
        slide_files.append(os.path.basename(slide.part.partname))
    print('展示顺序 slide 文件:', slide_files)
    assert len(slide_files) == 10, '页数应为 10，实际 %d' % len(slide_files)

    prs.save(TMP)
    print('阶段A完成，临时文件已保存')

    # ---------- 阶段B：重建备注 ----------
    with open(NOTES, encoding='utf-8') as f:
        notes_map = json.load(f)

    zin = zipfile.ZipFile(TMP, 'r')
    items = {n: zin.read(n) for n in zin.namelist()}
    zin.close()

    # 1) 给每个 slide 的 rels 添加 notesSlide 关系
    for i, fn in enumerate(slide_files, 1):
        rel_path = 'ppt/slides/_rels/%s.rels' % fn
        rel_xml = items[rel_path].decode('utf-8')
        ids = [int(m) for m in re.findall(r'Id="rId(\d+)"', rel_xml)]
        next_rid = (max(ids) + 1) if ids else 1
        new_rel = ('<Relationship Id="rId%d" Type="%s" '
                   'Target="../notesSlides/notesSlide%d.xml" />'
                   % (next_rid, RT_NOTES_SLIDE, i))
        rel_xml = rel_xml.replace('</Relationships>', new_rel + '</Relationships>')
        items[rel_path] = rel_xml.encode('utf-8')

    # 2) 写入每页 notesSlide 与它的 rels
    for i, fn in enumerate(slide_files, 1):
        text = notes_map['%02d' % i]
        items['ppt/notesSlides/notesSlide%d.xml' % i] = (
            notes_slide_xml(i * 10, text).encode('utf-8'))
        items['ppt/notesSlides/_rels/notesSlide%d.xml.rels' % i] = (
            notes_slide_rels_xml('../slides/%s' % fn).encode('utf-8'))

    # 3) 补全 notesMaster 的 spTree 占位符
    nm_path = 'ppt/notesMasters/notesMaster1.xml'
    nm = items[nm_path].decode('utf-8')
    body_sp = (
        '<p:sp><p:nvSpPr><p:cNvPr id="1" name="备注占位符 1"/><p:cNvSpPr/>'
        '<p:nvPr><p:ph type="body" idx="1"/></p:nvPr></p:nvSpPr><p:spPr/>'
        '<p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody></p:sp>')
    img_sp = (
        '<p:sp><p:nvSpPr><p:cNvPr id="2" name="幻灯片图像占位符 2"/><p:cNvSpPr/>'
        '<p:nvPr><p:ph type="sldImg"/></p:nvPr></p:nvSpPr><p:spPr/>'
        '<p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody></p:sp>')
    num_sp = (
        '<p:sp><p:nvSpPr><p:cNvPr id="3" name="灯片编号占位符 3"/><p:cNvSpPr/>'
        '<p:nvPr><p:ph type="sldNum" sz="quarter" idx="5"/></p:nvPr></p:nvSpPr>'
        '<p:spPr/><p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody></p:sp>')
    marker = '</p:grpSpPr></p:spTree>'
    nm = nm.replace(marker, '</p:grpSpPr>' + body_sp + img_sp + num_sp + '</p:spTree>', 1)
    items[nm_path] = nm.encode('utf-8')

    # 4) 重写 Content_Types：移除旧 notesSlide Override，添加 10 个
    ct_path = '[Content_Types].xml'
    ct = items[ct_path].decode('utf-8')
    ct = re.sub(
        r'<Override PartName="/ppt/notesSlides/notesSlide\d+\.xml"[^/]*/>', '', ct)
    add = ''.join(
        '<Override PartName="/ppt/notesSlides/notesSlide%d.xml" '
        'ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"/>'
        % i for i in range(1, 11))
    ct = ct.replace('</Types>', add + '</Types>')
    items[ct_path] = ct.encode('utf-8')

    # 5) 清除新生成的 1..10 之外的残留 notesSlide
    for k in list(items.keys()):
        m = re.match(r'ppt/notesSlides/(notesSlide\d+\.xml)', k)
        if m:
            n = int(re.search(r'\d+', m.group(1)).group())
            if n > 10:
                items.pop(k, None)
        m = re.match(r'ppt/notesSlides/_rels/(notesSlide\d+\.xml\.rels)', k)
        if m:
            n = int(re.search(r'\d+', m.group(1)).group())
            if n > 10:
                items.pop(k, None)

    # 6) 写回
    with zipfile.ZipFile(PPTX, 'w', zipfile.ZIP_DEFLATED) as zout:
        for name, data in items.items():
            zout.writestr(name, data)

    os.remove(TMP)
    print('阶段B完成，已写回:', PPTX)
    print('最终 notesSlide:',
          sorted(k for k in items if 'notesSlides/' in k and k.endswith('.xml')))


if __name__ == '__main__':
    main()