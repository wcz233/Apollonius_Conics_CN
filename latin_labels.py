#!/usr/bin/env python3
"""使用本目录中的译稿生成独立的英文字母点标版，原稿和原 PDF 不变。

python latin_labels.py                  # 用 XeLaTeX 编译
python latin_labels.py --check          # 只检查字段及版本标记
python latin_labels.py --source 新目录  # 仅导出可编译的 TeX 源码
python latin_labels.py --personal       # 仅生成本地个人研究版，不纳入版本库
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'book'
ENTRY = 'main_public_domain.tex'
OUTPUT = ROOT / 'Apollonius_Conics_PublicDomain_LatinLabels.pdf'
FOLDERS = ('figures', 'macros', 'public_chapters',)
EDITION = '英文字母点标版'


def replace_once(s: str, old: str, new: str) -> str:
    if s.count(old) != 1:
        raise ValueError(f'需要重新核对唯一的字段 {old[:60]!r}')
    return s.replace(old, new)


# 只在几何字段内把同形的 Z、H、O、P、X 当作 Ζ、Η、Ο、Ρ、Χ。
GREEK = 'ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ'
LATIN = 'ABCDEFGHIKLMNOPQRSTUVWXY'
NAMES = ('alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu '
         'nu xi omicron pi rho sigma tau upsilon phi chi psi omega').split()
LETTERS = dict(zip(NAMES, LATIN.lower()))
LETTERS.update({k.title(): v for k, v in zip(NAMES, LATIN)})
LETTERS.update(vartheta='h', varepsilon='e', varphi='v', gkoppa='j', gstigma='s', gsampi='z')
SAME_SHAPE = str.maketrans('ZHOPXo', 'FGPRWp')
GLYPH = re.compile(r'\\(' + '|'.join(LETTERS) + r')(?![a-zA-Z])')
ARG = re.compile(r'\\(gseg|gsq|gtri|gang|grect|mathrm)\{')
SIMPLE = re.compile(r"[ABEZHIKMNOPSTXo ,']+")
# 列举点位的 TeX 字段与拉丁文引语同在一行。只保护确实引用的原话。
QUOTE = re.compile(r'\\(?:emph|textit)\{[A-Za-z](?:[^{}]|\{[^{}]*\})*\}')
MODERN = re.compile(r'\\begin\{modernnote\}.*?\\end\{modernnote\}', re.S)


def brace_end(s: str, a: int) -> int:
    depth = 0
    for n in range(a, len(s)):
        if s[n] == '{':
            depth += 1
        elif s[n] == '}':
            depth -= 1
            if not depth:
                return n
    raise ValueError('公式花括号不配对')


def fields(s: str):
    """定位简单几何字段，复合面积算式由内部线段字段处理。"""
    for m in ARG.finditer(s):
        a = m.end() - 1
        for _ in range(2 if m[1] == 'grect' else 1):
            if s[a] != '{':
                raise ValueError(s[a:a+50])
            b = brace_end(s, a)
            value = s[a+1:b]
            if SIMPLE.fullmatch(GLYPH.sub('A', value)):
                # 这里不改命令名，先对原字段进行分词，避免二次转写。
                converted = re.sub(r"\\([A-Za-z]+)|[ZHOPXo]",
                                   lambda g: LETTERS[g[1]] if g[1] else g[0].translate(SAME_SHAPE),
                                   value)
                yield a + 1, b, converted.replace(' ', '')
            a = b + 1


def mark_up(name: Path, text: str) -> str:
    """从原稿的一组互不重叠的位置单次写出，避免 H→G 与 Θ→H 的串换。"""
    quoted = [(m.start(), m.end(), m[0]) for m in QUOTE.finditer(text) if '$' in m[0]]
    # 校勘者逐字抄录的印刷讹式。
    if name.stem == 'book2_props_15_23':
        raw = r'$\Lambda M \times MK = \Gamma X^2$'
        a = text.index(raw)
        quoted.append((a, a+len(raw), raw))
    modern = [(m.start(), m.end()) for m in MODERN.finditer(text)]
    last = text.index(r'记 $\Delta = |d^2 - dp|') if name.stem == 'book7_props_38_51' else len(text)
    spans = quoted + list(fields(text))

    for m in GLYPH.finditer(text):
        key = m[1]
        if key == 'Delta' and m.start() > last:
            continue  # 卷 VII 小结中的平方差常量
        if not key[0].isupper() and key not in ('gkoppa', 'gsampi', 'gstigma'):
            if name.stem == 'book2_props_50_53' and key == 'kappa':
                pass  # 卷 II 的辅助点
            elif not name.stem.startswith(('book5', 'book6', 'book7', 'book8')):
                continue
            elif any(a <= m.start() < b for a, b in modern):
                if not (name.stem == 'book5_props_44_54' and key == 'xi'):
                    continue  # 角度、参数、符号因子、函数等
            elif key == 'omega' and text[:m.start()].endswith(r'\sin'):
                continue
        value = r'\mathrm{' + LETTERS[key] + '}'
        if text[m.start()-1:m.start()] in ('_', '^'):
            value = '{' + value + '}'
        spans.append((m.start(), m.end(), value))

    # 字母 o 在这三卷对应小写 omicron。内层字段、引语和控制序列不得二次改写。
    if name.stem.startswith(('book5', 'book6')):
        for m in re.finditer(r'(?<![A-Za-z\\])o(?![A-Za-z])', text):
            spans.append((m.start(), m.end(), r'\mathrm{p}'))

    result, pos = [], 0
    for a, b, value in sorted(spans, key=lambda t: (t[0], -t[1])):
        if a < pos:
            if b > pos:
                raise ValueError(f'{name} 中字母字段交叉')
            continue
        result.extend((text[pos:a], value))
        pos = b
    return ''.join(result) + text[pos:]


def guide(text: str) -> str:
    a = text.index(r'\section*{二、古典点标')
    b = text.index(r'\end{table}', a) + len(r'\end{table}')
    lines = [
        r'\section*{二、图中标记与几何量的写法}',
        r'各卷按原字母次序转写点标，正文、公式与图中用字相同。'
        r'相连的字母仍依原顺序读。例如，线段 \greek{ΑΓ} 写作 $\gseg{AC}$，'
        r'角 \greek{ΖΗΘ} 写作 $\gang{FGH}$。坐标、参数及校勘所引的原文沿用原记号。',
        r'\begin{table}[H]',
        r'\centering\small',
        r'\setlength{\tabcolsep}{3.2pt}\renewcommand{\arraystretch}{1.12}',
        r'\begin{tabular}{@{}l*{12}{c}@{}}',
        r'\toprule',
    ]
    for n in (0, 12):
        for title, chars, fmt in [
            ('原字', GREEK, r'\greek{%s}'), ('本版', LATIN, r'$\mathrm{%s}$'),
            ('原字', GREEK.lower(), r'\greek{%s}'), ('本版', LATIN.lower(), r'$\mathrm{%s}$')
        ]:
            row = [title] + [fmt % ch for ch in chars[n:n+12]]
            lines.append(' & '.join(row) + r' \\')
        names_row = ['字母名'] + [r'\footnotesize ' + c.title() for c in NAMES[n:n+12]]
        lines.append(' & '.join(names_row) + r' \\')
        lines.append(r'\midrule' if n == 0 else r'\bottomrule')
    lines += [
        r'\end{tabular}',
        r'\caption{大小写点标对照}',
        r'\begin{minipage}{.89\linewidth}\footnotesize',
        r'卷 II、III 另有古字母 \greek{ϙ}、\greek{ϡ}、\greek{ϛ}，分别记作 j、z、s。'
        r'带撇的点仍加撇。小写 \greek{ϑ} 与 \greek{θ} 同记为 h。',
        r'\end{minipage}',
        r'\end{table}',
    ]
    return text[:a] + '\n'.join(lines) + text[b:]


def patch(name: Path, text: str) -> str:
    if name.parts[0] == 'macros':
        return text
    if name.stem == 'modern_notes_pilot':
        # 本地注记并列原图和外文版标记。这一行本身就是字形对照，保留两端。
        return replace_once(text, '本译本完整保留 Heiberg 原版希腊大写点标',
                            '本版按卷首对照表转写。Heiberg 原图用希腊字母标点')
    if name.stem == 'book1_props_42_51':
        for word in [r'E\Lambda BZ', r'\Lambda BZE']:
            left = r'\text{四边形}\,'
            text = text.replace(left + word, left + r'\mathrm{' + word + '}')
    if name.stem == 'book2_preface_01_14':
        text = text.replace('_H', '_G')
    if name.stem in ('book5_preface_01_12', 'book5_props_44_54'):
        text = text.replace('_{Z}', '_{F}').replace('_{H}', '_{G}')
    if name.stem == 'book3_props_01_15':
        text = text.replace('}{Γ, Δ}', '}{C, D}').replace('}{Γ}', '}{C}').replace('}{Δ}', '}{D}')
    for old, new in [
        ('（Heiberg 点标）', '（依海伯格本转写）'),
        ('全卷点标沿用 Halley 还原的希腊大写字母体系，以便与前四卷无缝衔接',
         '按 Halley 本的点位顺序转写，与前四卷用字一致'),
        (r'小写希腊字母 $o$', r'小写字母 $o$'),
        (r'希腊大写字母 $\Lambda$ 误抄为 $\mathrm{A}$', r'希腊大写字母 \greek{Λ} 误抄为 \greek{Α}'),
        (r'标准希腊字母（从 $\mathrm{A}$ 到 $\Omega$）', r'标准希腊字母（从 \greek{Α} 到 \greek{Ω}）'),
        (r'古体字母 koppa（$\gkoppa$）与 stigma（$\gstigma$）',
         r'古体字母 \greek{ϙ} 与 \greek{ϛ}（本版 $\gkoppa$、$\gstigma$）'),
        (r'古体字母 $\gkoppa,\gsampi$', r'古体字母 \greek{ϙ}、\greek{ϡ}（本版 $\gkoppa,\gsampi$）'),
        (r'形近的古体小写字母（$\varsigma$/$\omega$）', r'形近的古体小写字母（\greek{ς}/\greek{ω}）'),
    ]:
        text = text.replace(old, new)
    # 注释可能包含坐标算法的说明，保留原样。
    masked = []
    def hold(m: re.Match) -> str:
        masked.append(m[0])
        return f'\x01{len(masked)-1}\x02'

    text = re.sub(r'(?<!\\)%[^\n]*', hold, text)
    text = mark_up(name, text)
    text = re.sub(r'\x01([0-9]+)\x02', lambda m: masked[int(m[1])], text)
    if name.stem == 'frontmatter_conventions':
        text = guide(text)
    return text


def prepare(out: Path, entry: str, folders: tuple[str, ...]) -> None:
    """只读取列出的 TeX 目录，拒绝链接和未识别的扉页。"""
    paths = [SOURCE / entry]
    for folder in folders:
        base = SOURCE / folder
        if base.resolve() != base or not base.is_dir():
            raise FileNotFoundError(base)
        paths.extend(sorted(f for f in base.rglob('*') if f.suffix in ('.tex', '.sty', '.cls')))
    changed = covers = titles = 0
    for source in paths:
        if source.resolve() != source or not source.is_file():
            raise ValueError(source)
        name = source.relative_to(SOURCE)
        original = source.read_text(encoding='utf-8-sig')
        text = patch(name, original)
        if name.as_posix() == entry:
            text = replace_once(text, r'{\normalsize \today\par}',
                                r'{\small\sffamily ' + EDITION + r'\quad\textperiodcentered\quad \today\par}')
            covers += 1
        text, count = re.subn(r'(pdftitle\s*=\s*\{[^{}]+)\}', r'\1 · ' + EDITION + '}', text)
        titles += count
        target = out / name
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('x', encoding='utf-8', newline='\n') as f:
            f.write(text)
        changed += (text != original)
    if (covers, titles) != (1, 1):
        raise ValueError(f'扉页或标题计数异常 {covers}, {titles}')
    print(f'{entry}  核对 {len(paths)} 个文件，修改 {changed} 个。', flush=True)


def typeset(out: Path, entry: str, dest: Path) -> None:
    if dest.resolve() != dest or dest.is_symlink() or not dest.stem.endswith('_LatinLabels'):
        raise ValueError(dest)
    job = out / Path(entry).stem
    prev = None
    for step in range(1, 6):
        command = ['xelatex', '-no-shell-escape', '-interaction=nonstopmode',
                   '-file-line-error', '-halt-on-error', entry]
        run = subprocess.run(command, cwd=out, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if run.returncode or not job.with_suffix('.pdf').is_file():
            raise RuntimeError(run.stdout[-2400:].decode('utf-8', 'replace'))
        aux = [p.read_bytes() for p in sorted(out.iterdir()) if p.suffix in ('.aux', '.toc', '.out')]
        print(f'{entry}  第 {step} 遍', flush=True)
        if aux and aux == prev:
            break
        prev = aux
    else:
        raise RuntimeError('交叉引用未稳定')
    log = job.with_suffix('.log').read_text(encoding='utf-8', errors='replace')
    errors = [s for s in log.splitlines() if re.search(
        r'Missing character:|undefined (?:references|citations)|multiply defined labels|'
        r'Rerun to get|Label\(s\) may have changed|LaTeX Error', s, re.I)]
    if errors:
        raise RuntimeError('\n'.join(errors[:8]))
    # 先完成全部校验。在目标目录内原子替换同名的补丁版。
    with tempfile.TemporaryDirectory(prefix='labels-', dir=dest.parent) as tmp:
        if Path(tmp).resolve().parent != dest.parent:
            raise ValueError(tmp)
        scratch = Path(tmp) / dest.name
        shutil.copyfile(job.with_suffix('.pdf'), scratch)
        scratch.replace(dest)
    print(dest)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--source', type=Path, metavar='DIR')
    parser.add_argument('--personal', action='store_true')
    args = parser.parse_args()
    entry, dest, folders = ENTRY, OUTPUT, FOLDERS
    if args.personal:
        entry = 'main_complete_personal.tex'
        dest = ROOT / OUTPUT.name.replace('_PublicDomain_', '_Personal_')
        folders += ('copyrighted_chapters',)
    with tempfile.TemporaryDirectory(prefix='latin-labels-', dir=ROOT) as tmp:
        out = Path(tmp)
        if out.resolve().parent != ROOT:
            raise ValueError(out)
        prepare(out, entry, folders)
        if args.source:
            shutil.copytree(out, args.source)
        elif not args.check:
            typeset(out, entry, dest)


if __name__ == '__main__':
    main()
