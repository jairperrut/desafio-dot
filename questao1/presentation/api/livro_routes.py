from fastapi import APIRouter, HTTPException, Query, Depends
from typing import List, Optional
from questao1.presentation.schemas.livro_schema import LivroSchema, LivroRespostaSchema
from questao1.presentation.dependencies import get_dependency_container, DependencyContainer
from questao1.application.dtos.livro_dto import CadastrarLivroDTO, BuscarLivrosDTO, ListarLivrosDTO
from questao1.domain.exceptions import DomainValidationException


router = APIRouter(prefix="/livros", tags=["Livros"])


@router.post(
    "",
    response_model=LivroRespostaSchema,
    status_code=201,
    summary="Cadastrar um novo livro",
    description="Cadastra um novo livro na biblioteca virtual"
)
def cadastrar_livro(
    livro: LivroSchema,
    container: DependencyContainer = Depends(get_dependency_container)
):
    try:
        # Criar DTO a partir do schema
        dto = CadastrarLivroDTO(
            titulo=livro.titulo,
            autor=livro.autor,
            data_publicacao=livro.data_publicacao,
            resumo=livro.resumo
        )
        
        # Executar use case
        use_case = container.get_cadastrar_livro_use_case()
        resultado = use_case.executar(dto)
        
        # Retornar resposta
        return LivroRespostaSchema(
            id=resultado.id,
            titulo=resultado.titulo,
            autor=resultado.autor,
            data_publicacao=resultado.data_publicacao,
            resumo=resultado.resumo
        )
    except DomainValidationException as e:
        # Retornar erro estruturado com todos os problemas de validação
        raise HTTPException(
            status_code=400,
            detail={
                "message": "Erro de validação",
                "errors": e.to_dict()
            }
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro interno: {str(e)}")


@router.get(
    "",
    response_model=List[LivroRespostaSchema],
    summary="Listar todos os livros",
    description="Lista todos os livros cadastrados com paginação"
)
def listar_livros(
    skip: int = Query(0, ge=0, description="Número de registros a pular"),
    limit: int = Query(100, ge=1, le=1000, description="Número máximo de registros"),
    container: DependencyContainer = Depends(get_dependency_container)
):
    try:
        dto = ListarLivrosDTO(skip=skip, limit=limit)
        
        use_case = container.get_listar_livros_use_case()
        resultados = use_case.executar(dto)
        
        return [
            LivroRespostaSchema(
                id=r.id,
                titulo=r.titulo,
                autor=r.autor,
                data_publicacao=r.data_publicacao,
                resumo=r.resumo
            )
            for r in resultados
        ]
    except DomainValidationException as e:
        raise HTTPException(
            status_code=400,
            detail={
                "message": "Erro de validação",
                "errors": e.to_dict()
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro interno: {str(e)}")


@router.get(
    "/buscar",
    response_model=List[LivroRespostaSchema],
    summary="Buscar livros",
    description="Busca livros por título e/ou autor"
)
def buscar_livros(
    titulo: Optional[str] = Query(None, description="Termo de busca no título"),
    autor: Optional[str] = Query(None, description="Termo de busca no autor"),
    container: DependencyContainer = Depends(get_dependency_container)
):
    try:
        dto = BuscarLivrosDTO(titulo=titulo, autor=autor)
        
        use_case = container.get_buscar_livros_use_case()
        resultados = use_case.executar(dto)
        
        return [
            LivroRespostaSchema(
                id=r.id,
                titulo=r.titulo,
                autor=r.autor,
                data_publicacao=r.data_publicacao,
                resumo=r.resumo
            )
            for r in resultados
        ]
    except DomainValidationException as e:
        raise HTTPException(
            status_code=400,
            detail={
                "message": "Erro de validação",
                "errors": e.to_dict()
            }
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro interno: {str(e)}")


@router.get(
    "/{livro_id}",
    response_model=LivroRespostaSchema,
    summary="Obter um livro específico",
    description="Obtém os detalhes de um livro pelo ID"
)
def obter_livro(
    livro_id: int,
    container: DependencyContainer = Depends(get_dependency_container)
):
    try:
        use_case = container.get_obter_livro_use_case()
        resultado = use_case.executar(livro_id)
        
        return LivroRespostaSchema(
            id=resultado.id,
            titulo=resultado.titulo,
            autor=resultado.autor,
            data_publicacao=resultado.data_publicacao,
            resumo=resultado.resumo
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro interno: {str(e)}")
