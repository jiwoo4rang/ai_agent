# app/rag/loader.py
from pathlib import Path

from docx import Document as WordDocument
from docx.table import Table
from langchain_core.documents import Document
from pypdf import PdfReader

from app.rag.hwp_loader import HWPLoader


def load_txt(path: Path) -> list[Document]:
    """텍스트 파일 → Document 1개"""
    text = path.read_text(encoding="utf-8")
    return [Document(page_content=text, metadata={"source": path.as_posix()})]


def load_pdf(path: Path) -> list[Document]:
    """PDF → 페이지마다 Document 1개 (page는 0부터 센다)"""
    reader = PdfReader(path)
    return [
        Document(page_content=page.extract_text(), metadata={"source": path.as_posix(), "page": i})
        for i, page in enumerate(reader.pages)
    ]


def load_docx(path: Path) -> list[Document]:
    """Word(.docx) → Document 1개 (본문의 문단과 표를 순서대로 읽는다)"""
    lines = []
    for block in WordDocument(str(path)).iter_inner_content():
        if isinstance(block, Table):  # 표는 한 행을 한 줄로
            lines += [" | ".join(cell.text for cell in row.cells) for row in block.rows]
        else:
            lines.append(block.text)
    text = "\n".join(line for line in lines if line.strip())
    return [Document(page_content=text, metadata={"source": path.as_posix()})]


# 확장 — app/rag/loader.py의 load_document() 변경 부분
def load_document(path: str | Path) -> list[Document]:
    """파일 확장자에 맞는 방법으로 문서를 읽는다. (txt·md·pdf·hwp·docx)"""
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix in (".txt", ".md"):   # 마크다운도 글자만 있는 파일이라 같은 방법으로 읽는다
        return load_txt(path)
    if suffix == ".pdf":
        return load_pdf(path)
    if suffix == ".docx":
        return load_docx(path)
    if suffix == ".hwp":
        return HWPLoader(path).load()
    raise ValueError(f"읽을 수 없는 형식이다: {suffix}")