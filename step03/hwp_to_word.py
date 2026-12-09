# step03/hwp_to_word.py — HWP를 문서 로더로 읽어 Word(.docx)에 추가한다
# 실행: uv run python -m step03.hwp_to_word [HWP 파일] [Word 파일]
import sys
from pathlib import Path

from docx import Document as WordDocument  # LangChain의 Document와 이름이 겹치지 않게

from app.rag.loader import load_document


def hwp_to_word(hwp_path: str, word_path: str) -> int:
    """HWP 본문을 Word 파일 끝에 추가하고, 추가한 문단 수를 돌려준다."""
    docs = load_document(hwp_path)  # 구역(Section)마다 Document 1개

    target = Path(word_path)
    word = WordDocument(target) if target.exists() else WordDocument()

    word.add_heading(Path(hwp_path).stem, level=1)
    count = 0
    for doc in docs:
        for line in doc.page_content.splitlines():
            if line.strip():
                word.add_paragraph(line.strip())
                count += 1

    target.parent.mkdir(parents=True, exist_ok=True)
    word.save(target)
    return count


if __name__ == "__main__":
    hwp = sys.argv[1] if len(sys.argv) > 1 else "data/docs/alab_rules.hwp"
    out = sys.argv[2] if len(sys.argv) > 2 else "data/docs/alab_rules.docx"
    print(f"{out}에 {hwp_to_word(hwp, out)}개 문단을 추가했다")
