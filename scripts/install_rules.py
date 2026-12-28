"""Opt-in, local-only Markdown rules installer; standard library only."""
import argparse
import os
from pathlib import Path
import stat
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {"codex": "AGENTS.md", "claude": "CLAUDE.md", "gemini": "GEMINI.md", "cursor": "AGENTS.md", "generic": "KEE-RULES.md"}
START = "<!-- KEE:BEGIN -->"
END = "<!-- KEE:END -->"

def make_block(lang):
    ref = ROOT / "skills/ken-evidence-engineering/references" / ("PROMPT.md" if lang == "vi" else "PROMPT.en.md")
    core = ref.read_text(encoding="utf-8").strip()
    if lang == "vi":
        head = "## Ken Evidence Engineering (KEE)\nTác giả: Xuân Văn; biệt danh: Ken.\n\nĐọc đủ 16 nguyên tắc dưới đây khi bắt đầu mỗi nhiệm vụ liên quan. Áp dụng theo phạm vi, chứng minh bằng test và báo rõ giới hạn. Nếu không đọc được nội dung, báo người dùng; không nhận là đã áp dụng. Không ghi đè quyền hạn, STOP, bảo mật hay phê duyệt đang có."
    else:
        head = "## Ken Evidence Engineering (KEE)\nAuthor: Xuân Văn; alias: Ken.\n\nRead all 16 principles below at the start of each relevant task. Apply them within the authorized scope, verify with checks and state limitations. If you cannot read them, tell the user; do not claim activation. Never override existing authority, STOP, security or approvals."
    return START + "\n" + head + "\n\n" + core + "\n" + END + "\n"

def merge(old, block):
    a,b = old.count(START),old.count(END)
    if a != b or a > 1 or (a and old.index(START) > old.index(END)):
        raise ValueError("Ambiguous KEE markers; inspect manually")
    if a == 1:
        left = old.index(START); right = old.index(END, left)+len(END)
        if right<len(old) and old[right]=="\n": right+=1
        return old[:left]+block+old[right:]
    return old + ("\n\n" if old and not old.endswith("\n\n") else "") + block

def apply_rules(project,kind,lang,apply=False):
    directory=Path(project).resolve(strict=True)
    if not directory.is_dir(): raise ValueError("Choose an existing project directory")
    target=directory/TARGETS[kind]
    if target.is_symlink() or (target.exists() and not target.is_file()):
        raise ValueError("Refusing symlink or non-regular target")
    existing=target.exists()
    original=target.read_bytes() if existing else b""
    old=original.decode("utf-8")
    newline="\r\n" if "\r\n" in old else "\n"
    fresh=merge(old.replace("\r\n","\n"),make_block(lang)).replace("\n",newline).encode("utf-8")
    if original==fresh: return {"state":"unchanged","target":str(target),"backup":None}
    if not apply: return {"state":"preview","target":str(target),"backup":None}
    if target.is_symlink() or target.exists()!=existing or (existing and target.read_bytes()!=original):
        raise ValueError("Target changed; retry preview")
    backup=None
    if existing:
        backup=target.with_name(target.name+".kee-backup-"+str(time.time_ns()))
        with backup.open("xb") as f: f.write(original)
    fd, name=tempfile.mkstemp(prefix=".kee-",dir=directory)
    try:
        with os.fdopen(fd,"wb") as f: f.write(fresh)
        if existing: os.chmod(name,stat.S_IMODE(target.stat().st_mode))
        if target.is_symlink() or target.exists()!=existing or (existing and target.read_bytes()!=original):
            raise ValueError("Target changed; no replacement performed")
        os.replace(name,target)
    finally:
        if os.path.exists(name): os.unlink(name)
    return {"state":"applied","target":str(target),"backup":str(backup) if backup else None}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project",required=True)
    p.add_argument("--kind",choices=TARGETS,required=True)
    p.add_argument("--lang",choices=["vi","en"],default="vi")
    p.add_argument("--apply",action="store_true")
    a=p.parse_args()
    try: print(apply_rules(a.project,a.kind,a.lang,a.apply))
    except (OSError,ValueError,UnicodeError) as e: p.exit(1,str(e)+"\n")
if __name__=="__main__": main()
