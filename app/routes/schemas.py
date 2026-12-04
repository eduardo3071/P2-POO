from pydantic import BaseModel, Field


class ChamadoCriar(BaseModel):
    tipo: str = Field(examples=["rede"],
                        description="Tipo do chamado: hardware, software ou rede")
    titulo: str = Field(examples=["Wi-Fi caiu no bloco B"],
                        description="Resumo curto do problema")
    descricao: str = Field(examples=["Sem sinal nas salas 201 a 205."],
                            description="Detalhes do problema relatado")
    solicitante_id: int = Field(examples=[1],
                                description="ID do solicitante que abriu o chamado")
    tecnico_id: int | None = Field(default=None, examples=[1],
                                    description="ID do técnico responsável (opcional)")


class ChamadoAlterar(BaseModel):
    titulo: str | None = Field(default=None,
                                description="Novo título do chamado (opcional)")
    descricao: str | None = Field(default=None,
                                    description="Nova descrição do chamado (opcional)")
    tecnico_id: int | None = Field(default=None,
                                    description="ID do novo técnico responsável (opcional)")


class ChamadoFechar(BaseModel):
    solucao: str = Field(examples=["Roteador reiniciado e firmware atualizado."],
                            description="Descrição da solução aplicada para resolver o chamado")


class SolicitanteCriar(BaseModel):
    nome: str = Field(examples=["Ana Souza"],
                        description="Nome completo do solicitante")
    email: str = Field(examples=["ana@fatec.sp.gov.br"],
                        description="E-mail institucional do solicitante")


class TecnicoCriar(BaseModel):
    nome: str = Field(examples=["Carlos Lima"],
                        description="Nome completo do técnico")
