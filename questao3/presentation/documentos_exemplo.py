from typing import List
from questao3.domain.entities.documento import Documento


class DocumentosExemplo:
    @staticmethod
    def obter_documentos() -> List[Documento]:
        documentos = [
            Documento(
                id="doc_001",
                conteudo="Python é uma linguagem de programação de alto nível, conhecida por sua sintaxe clara e legível. É amplamente utilizada em ciência de dados, machine learning e desenvolvimento web.",
                metadados={"categoria": "Python", "tipo": "introdução"}
            ),
            Documento(
                id="doc_002",
                conteudo="Machine Learning é um subcampo da inteligência artificial que permite que sistemas aprendam e melhorem a partir da experiência sem serem explicitamente programados. Utiliza algoritmos e modelos estatísticos.",
                metadados={"categoria": "IA", "tipo": "conceito"}
            ),
            Documento(
                id="doc_003",
                conteudo="JavaScript é a linguagem de programação mais popular para desenvolvimento web front-end. É executada no navegador e permite criar interfaces interativas e dinâmicas.",
                metadados={"categoria": "JavaScript", "tipo": "introdução"}
            ),
            Documento(
                id="doc_004",
                conteudo="Deep Learning é uma técnica de machine learning baseada em redes neurais artificiais com múltiplas camadas. É especialmente eficaz para processamento de imagens, linguagem natural e reconhecimento de padrões.",
                metadados={"categoria": "IA", "tipo": "técnica"}
            ),
            Documento(
                id="doc_005",
                conteudo="Docker é uma plataforma para desenvolver, enviar e executar aplicações em containers. Containers permitem empacotar aplicações com todas as suas dependências de forma isolada.",
                metadados={"categoria": "DevOps", "tipo": "ferramenta"}
            ),
            Documento(
                id="doc_006",
                conteudo="React é uma biblioteca JavaScript para construir interfaces de usuário. Desenvolvido pelo Facebook, utiliza componentes reutilizáveis e um virtual DOM para otimizar performance.",
                metadados={"categoria": "JavaScript", "tipo": "framework"}
            ),
            Documento(
                id="doc_007",
                conteudo="Natural Language Processing (NLP) é uma área da IA que permite computadores entenderem, interpretarem e gerarem linguagem humana. Aplicações incluem tradução automática, chatbots e análise de sentimento.",
                metadados={"categoria": "IA", "tipo": "subcampo"}
            ),
            Documento(
                id="doc_008",
                conteudo="Git é um sistema de controle de versão distribuído usado para rastrear mudanças no código fonte durante o desenvolvimento de software. GitHub é uma plataforma popular que hospeda repositórios Git.",
                metadados={"categoria": "DevOps", "tipo": "ferramenta"}
            ),
            Documento(
                id="doc_009",
                conteudo="APIs RESTful são interfaces de programação de aplicações que seguem os princípios REST. Permitem comunicação entre sistemas através de operações HTTP como GET, POST, PUT e DELETE.",
                metadados={"categoria": "Web", "tipo": "arquitetura"}
            ),
            Documento(
                id="doc_010",
                conteudo="TensorFlow é uma biblioteca open-source para computação numérica e machine learning desenvolvida pelo Google. É amplamente utilizada para treinar e implementar modelos de deep learning.",
                metadados={"categoria": "IA", "tipo": "framework"}
            )
        ]
        return documentos
