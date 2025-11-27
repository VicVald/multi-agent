"""
Script para extração de dados utilizando Docling.
Extrai conteúdo dos links de cursos e do HTML do site,
armazenando os resultados em JSON na pasta processed_data.
"""

import json
from pathlib import Path

from docling.document_converter import DocumentConverter


# Diretórios
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw_data"
PROCESSED_DATA_DIR = DATA_DIR / "processed_data"

# Garante que a pasta processed_data exista
PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)


def extract_from_urls(urls: list[str], output_file: str) -> list[dict]:
    """
    Extrai conteúdo de uma lista de URLs usando Docling.
    
    Args:
        urls: Lista de URLs para extrair
        output_file: Nome do arquivo JSON de saída
        
    Returns:
        Lista de dicionários com os dados extraídos
    """
    converter = DocumentConverter()
    results = []
    
    for url in urls:
        print(f"Extraindo: {url}")
        try:
            result = converter.convert(url)
            doc_data = {
                "source": url,
                "content": result.document.export_to_markdown(),
                "metadata": {
                    "title": getattr(result.document, "title", None),
                }
            }
            results.append(doc_data)
            print(f"  ✓ Extraído com sucesso")
        except Exception as e:
            print(f"  ✗ Erro ao extrair {url}: {e}")
            results.append({
                "source": url,
                "content": None,
                "error": str(e)
            })
    
    # Salva em JSON
    output_path = PROCESSED_DATA_DIR / output_file
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    print(f"\nDados salvos em: {output_path}")
    return results


def extract_from_html(html_file: Path, output_file: str) -> dict:
    """
    Extrai conteúdo de um arquivo HTML local usando Docling.
    
    Args:
        html_file: Caminho para o arquivo HTML
        output_file: Nome do arquivo JSON de saída
        
    Returns:
        Dicionário com os dados extraídos
    """
    converter = DocumentConverter()
    
    print(f"Extraindo: {html_file}")
    try:
        result = converter.convert(str(html_file))
        doc_data = {
            "source": str(html_file),
            "content": result.document.export_to_markdown(),
            "metadata": {
                "title": getattr(result.document, "title", None),
            }
        }
        print(f"  ✓ Extraído com sucesso")
    except Exception as e:
        print(f"  ✗ Erro ao extrair {html_file}: {e}")
        doc_data = {
            "source": str(html_file),
            "content": None,
            "error": str(e)
        }
    
    # Salva em JSON
    output_path = PROCESSED_DATA_DIR / output_file
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(doc_data, f, ensure_ascii=False, indent=2)
    
    print(f"\nDados salvos em: {output_path}")
    return doc_data


def load_urls_from_file(file_path: Path) -> list[str]:
    """
    Carrega URLs de um arquivo de texto (uma URL por linha).
    
    Args:
        file_path: Caminho para o arquivo de URLs
        
    Returns:
        Lista de URLs
    """
    with open(file_path, "r", encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip()]
    return urls


def main():
    """Função principal que executa a extração de dados."""
    
    print("=" * 60)
    print("Iniciando extração de dados com Docling")
    print("=" * 60)
    
    # 1. Extrai dados dos links de cursos
    print("\n[1/2] Extraindo dados dos links de cursos...")
    cursos_link_file = RAW_DATA_DIR / "cursos_link.txt"
    
    if cursos_link_file.exists():
        urls = load_urls_from_file(cursos_link_file)
        print(f"Encontradas {len(urls)} URLs para processar")
        extract_from_urls(urls, "cursos_data.json")
    else:
        print(f"Arquivo não encontrado: {cursos_link_file}")
    
    # 2. Extrai dados do HTML do site
    print("\n[2/2] Extraindo dados do HTML do site...")
    site_html_file = RAW_DATA_DIR / "site.html"
    
    if site_html_file.exists():
        extract_from_html(site_html_file, "site_data.json")
    else:
        # Tenta buscar em data/site.html
        site_html_file_alt = DATA_DIR / "site.html"
        if site_html_file_alt.exists():
            extract_from_html(site_html_file_alt, "site_data.json")
        else:
            print(f"Arquivo não encontrado: {site_html_file}")
    
    print("\n" + "=" * 60)
    print("Extração concluída!")
    print("=" * 60)


if __name__ == "__main__":
    main()
