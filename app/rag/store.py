import logging
from pathlib import Path

from langchain_chroma import Chroma      # 서랍(벡터 DB) 클래스
from langchain_openai import OpenAIEmbeddings       # 글 → 숫자로 바꾸는 번역기 클래스

from app.config import EMBEDDING_MODEL, RULES_PATH, VECTORDB_DIR    # 설정 메모판
from app.rag.loader import load_document        # 읽는 사람
from app.rag.splitter import split_by_article   # 가위질하는 사람

logger = logging.getLogger(__name__)
COLLECTION = "alab_rules"


def get_embeddings() -> OpenAIEmbeddings:
    return OpenAIEmbeddings(model=EMBEDDING_MODEL, check_embedding_ctx_length=False)


def build_vectorstore(path: str = RULES_PATH) -> Chroma:
    """규정 문서를 조항으로 나눠 임베딩하고 Chroma에 저장한다."""
    chunks = split_by_article(load_document(path))
    store = Chroma.from_documents(
        chunks,
        get_embeddings(),
        collection_name=COLLECTION,
        persist_directory=VECTORDB_DIR,
        ids=[chunk.metadata["article"] for chunk in chunks],
    )
    logger.info("벡터 DB 생성: %s, 청크 %d개", path, len(chunks))
    return store


def get_vectorstore() -> Chroma:
    """저장된 벡터 DB가 있으면 열고, 없으면 새로 만든다."""
    if Path(VECTORDB_DIR).exists():
        store = Chroma(
            collection_name=COLLECTION,
            embedding_function=get_embeddings(),
            persist_directory=VECTORDB_DIR,
        )
        if store._collection.count() > 0:
            return store
    return build_vectorstore()
