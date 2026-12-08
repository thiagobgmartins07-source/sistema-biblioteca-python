from random import randint, choice
from rich import print
from abc import ABC, abstractmethod


class Personagem(ABC):
    def __init__(self, nome, vida):
        golpes = ['Pulo giratorio', 'Magia Estatica', 'Soco Voador', 'Rasteria Flutuante']
        escolhido = choice(golpes)
        self.nome = nome
        self.vida = vida
        self.golpes = escolhido

    def atacar(self, alvo):
        dano = randint(1, 100)  # ✅ guarda o número sorteado numa variável local
        print(f'[blue]{self.nome}[/]([magenta]{self.vida})[/] atacou [red]{alvo.nome}({alvo.vida})[/] com [yellow]{self.golpes}[/] causando [red]{dano}[/] de dano!')
        alvo.receber_dano(dano)  # ✅ passa o dano pro alvo

    def receber_dano(self,dano):
        self.vida-=dano
        print(f'{self.nome} agora tem {self.vida} pontos de vida.')

    @abstractmethod
    def curar(self):
        pass



class Guerreiro(Personagem):
    def curar(self):
        cura=randint(1,100)
        self.vida+=cura
        print(f'[red]{self.nome}[/] usou uma poção e curou [green]{cura} pontos[/]! Vida atual: [blue]{self.vida}[/]')


class Mago(Personagem):
    def curar(self):
        cura=randint(1,100)
        self.vida += cura
        print(f'[red]{self.nome} [/]lançou um feitiço de cura em [green]{cura} pontos[/]! Vida atual: [blue]{self.vida}[/]')



