"Day 2 : Document loading and chucking"
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters  import RecursiveCharacterTextSplitter


def load_single_pdf(pdffilepath: Path) -> list:
    loader = PyPDFLoader(pdffilepath)
    pages = loader.load()
    print (f" loaded {len(pages)} pages")
    return pages

def explore_document_structure(pages: list) -> None:
    if not pages:
        print(f"No pages found")
        return None
    
    first_page = pages[0]
    print(f"Check page content {first_page.page_content[0:100]}")
    print(first_page.metadata)


def split_into_chunks(
        pages: list,
        chuck_size: int,
        chuck_overlap: int
) -> list:
    print(f"\n" + "="*60)
    print("Chucking document")
    print(f" chuck size {chuck_size}, overlap {chuck_overlap}")
    print("="*60)
    splitter = RecursiveCharacterTextSplitter(
    chunk_size=chuck_size,
    chunk_overlap=chuck_overlap,
    length_function=len,
    separators=["\n\n", "\n", ". ", " ", ""]
)

    chunks = splitter.split_documents(pages)

    # splitter = RecursiveCharacterTextSplitter(
    #     pages=pages,
    #     chuck_size=chuck_size,
    #     chuck_overlap=chuck_overlap,
    #     length_function=len,
    #     # separators=["\n\n","\n",". "," ",""],
    #     separators=["\n\n", "\n", ". ", " ", ""]
    # )
    # chucks = splitter.split_documents(pages)
    print(f"\n Result:")
    print(f"  Input Pages: {len(pages)}")
    print(f"  Output chucks: {len(chunks)}")
    print(f"  Avg chuck siz: {sum(len(c.page_content) for c in chunks) // len(chunks)} chars")
    return chunks

def demonstrate_chunk_size(pages: list):
    sizes = [200,500,700]
    for size in sizes:
        splitter = RecursiveCharacterTextSplitter(
            chunk_size = size,
            chunk_overlap = 50
        )
        chunks = splitter.split_documents(pages)
        print(f"Size of chunks : {size} , Length of chunks : {len(chunks)}")

def display_chunk_example(chunks: list, num_example: int= 3):
    for i , chunk in enumerate(chunks[:num_example]):
        print(f"\n --- chunk {i+1}---")
        print(f"lenght: {len(chunk.page_content)} chars")
        print(f"sources: {chunk.metadata.get('soruce','unknown')}")
        print(f"page: {chunk.metadata.get('page','unknown')}")
        print(f"content preview: \n {chunk.page_content[:200]}........")
# Main function 
documents = load_single_pdf(Path(r".\documents\Researchpaper_BERT.pdf"))

# text = documents[0].page_content
# print(text[:100])
# explore_document_structure(documents)
chunks = split_into_chunks(documents, chuck_size=500,chuck_overlap=50)
# chunks = demonstrate_chunk_size(documents)
display_chunk_example(chunks=chunks)