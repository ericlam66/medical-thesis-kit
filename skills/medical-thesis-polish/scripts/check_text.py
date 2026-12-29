"""Local, read-only review of visible number, unit, citation and marker changes."""
from argparse import ArgumentParser
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path
import re
import sys
import unicodedata
from xml.etree import ElementTree as ET
from zipfile import ZipFile, BadZipFile

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
TOKENS = re.compile(
    r"(?P<cite>\[\s*\d+(?:\s*[,、\-~–—]\s*\d+)*\s*\])"
    r"|(?P<measure>(?<![A-Za-z])(?:AUC|AUROC|HR|OR|RR|CI|ICC|SHAP|κ|C[- ]index|ROC)(?![A-Za-z])|(?<![A-Za-z])P(?=\s*[<>=≤≥]))"
    r"|(?P<unit>(?<![A-Za-z])(?:mm(?:3|2|Hg)?|cm(?:2|3)?|kg|mL|μL|uL|ng|mg|dL|μmol|mmol|HU|ms|mGy|mSv)(?![A-Za-z])|(?<=\d)\s*(?:例|支|处|年|个月|天|次|人年|人|小时|分(?:钟)?|秒|个节段|个百分点))"
    r"|(?P<num>(?:<=|>=|[<>≤≥=≈±])?\s*[+\-]?\s*(?:\d+(?:,\d{3})*(?:\.\d+)?|\.\d+)(?:[eE][+\-]?\d+)?\s*[%‰]?)",
    flags=re.IGNORECASE
)

def read(path):
    if path.suffix.lower() in ('.txt','.md'):
        return path.read_text(encoding='utf-8-sig'), []
    if path.suffix.lower() != '.docx':
        raise ValueError("仅支持 UTF-8 的 TXT、MD 或 DOCX")
    with ZipFile(path) as z:
        if z.getinfo('word/document.xml').file_size > 100_000_000:
            raise ValueError("文档正文过大，请分章导出")
        root = ET.fromstring(z.read('word/document.xml'))
    warn=[]
    for name,label in [('ins','插入修订'),('del','删除修订'),('drawing','嵌图'),('fldChar','域'),('txbxContent','文本框'),('moveFrom','移动修订')]:
        if next(root.iter(W+name),None) is not None:
            warn.append(label)
    return '\n'.join(''.join(n.text or '' for n in p.iter(W+'t')) for p in root.iter(W+'p')),warn

def tokens(s):
    s=unicodedata.normalize('NFKC',s).replace('−','-').replace('﹣','-')
    s=s.replace('>=','≥').replace('<=','≤')
    return [(m.lastgroup, re.sub(r'\s+','',m.group())) for m in TOKENS.finditer(s)]

def check(a,b,limit=12):
    old,new=tokens(a),tokens(b)
    if not old or not new:
        raise ValueError("一侧未检出可比的数字、单位或引用标记，请核对材料是否只有图片或改用人工复核")
    print('原稿标记 %s，修订稿标记 %s。检查范围仅限可读文字。' % (len(old),len(new)))
    if old==new:
        print('所选标记序列一致。仍须核对数值归属、方向、分母、终点及因果措辞。')
        return 0
    print("发现差别，以下供定位，不能据此判定正误。")
    for label,counts in [('原稿多出',Counter(old)-Counter(new)),('修订稿多出',Counter(new)-Counter(old))]:
        print(label, ' / '.join(f'{x[1]} × {c}' for x,c in counts.most_common(limit)) or '无')
    if Counter(old)==Counter(new):
        print('数量相同但标记顺序有变化，核查重排与组别。')
    if max(len(old),len(new))<=3500:
        displayed=0
        for mode,i,j,k,l in SequenceMatcher(None,old,new,autojunk=False).get_opcodes():
            if mode=='equal':continue
            def around(seq,start,stop):
                return ' '.join(x[1] for x in seq[max(0,start-2):min(stop+2,start+9)])
            print(f'原序号 {i+1} 附近 {around(old,i,j)} → 修订序号 {k+1} 附近 {around(new,k,l)}')
            displayed+=1
            if displayed>=limit:break
    else:
        print('长稿只汇总数量并比较全序列。建议按章节再查。')
    return 1

def main():
    arg=ArgumentParser(description=__doc__)
    arg.add_argument('before',type=Path)
    arg.add_argument('after',type=Path)
    opt=arg.parse_args()
    try:
        a,wa=read(opt.before)
        b,wb=read(opt.after)
        if wa or wb:
            print('注意稿件含有'+'、'.join(sorted(set(wa+wb)))+'，请人工核查。')
        return check(a,b)
    except (ValueError,KeyError,OSError,ET.ParseError,BadZipFile) as exc:
        print('无法完成核对。',exc,file=sys.stderr)
        return 2

if __name__=='__main__':
    sys.exit(main())
