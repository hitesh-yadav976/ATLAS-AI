from app.observability import trace
from functools import lru_cache
from pinecone import Pinecone
from app.config import settings


@lru_cache(maxsize=1)
def index():
    """Return an initialized Pinecone index. Safe for repeated requests in one process."""
    s = settings()
    if not s.pinecone_api_key:
        raise RuntimeError("PINECONE_API_KEY is missing from .env")
    if not s.pinecone_index_name:
        raise RuntimeError("PINECONE_INDEX_NAME is missing from .env")
    pc = Pinecone(api_key=s.pinecone_api_key)
    if s.pinecone_index_host:
        return pc.index(host=s.pinecone_index_host)
    return pc.index(name=s.pinecone_index_name)

def namespace(tenant):
    return 'tenant-' + tenant

@trace("upsert")
def upsert(tenant, documents):
    return index().documents.upsert(
        namespace=namespace(tenant),
        documents=documents,
    )

@trace("search")
def search(tenant, query, groups, owner, limit=5):
    acl = {'$or': [{'allowed_groups': {'$in': list(groups)}},
                   {'owner_sub': {'$eq': owner}}]}
    result = index().documents.search(
        namespace=namespace(tenant),
        top_k=limit,
        score_by=[{'type': 'embed', 'fields': ['chunk_text'], 'query': query}],
        include_fields=['document_id', 'title', 'page', 'chunk_text'],
        filter=acl,
    )
    return [
        {
            'id': document.id,
            'score': document.score,
            'metadata': {
                'document_id': document.get('document_id', ''),
                'title': document.get('title', ''),
                'page': document.get('page', 1),
                'text': document.get('chunk_text', ''),
            },
        }
        for document in result.matches
    ]

def delete_document(tenant, ids):
    if ids:
        index().documents.delete(namespace=namespace(tenant), ids=ids)