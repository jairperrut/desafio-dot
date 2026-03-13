from questao2.domain.entities.mensagem import Mensagem
from questao2.domain.entities.conversacao import Conversacao
from questao2.domain.services.i_chat_service import IChatService
from questao2.application.dtos.pergunta_dto import PerguntaDTO
from questao2.application.dtos.resposta_dto import RespostaDTO


class ProcessarPerguntaUseCase:
    def __init__(self, chat_service: IChatService, conversacao: Conversacao):
        self._chat_service = chat_service
        self._conversacao = conversacao
    
    def executar(self, pergunta_dto: PerguntaDTO) -> RespostaDTO:
        mensagem_usuario = Mensagem(
            conteudo=pergunta_dto.texto,
            tipo='user'
        )
        self._conversacao.adicionar_mensagem(mensagem_usuario)
        
        resposta_texto = self._chat_service.processar_pergunta(pergunta_dto.texto)
        
        mensagem_assistente = Mensagem(
            conteudo=resposta_texto,
            tipo='assistant'
        )
        self._conversacao.adicionar_mensagem(mensagem_assistente)
        
        return RespostaDTO(texto=resposta_texto)
