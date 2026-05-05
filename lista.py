
#criando uma lista de animais
animais = ["cachorro", "urso", "ornitorrinco","escorpião"]

#inserindo um item na lista
animais.append("cavalo")
animais.append("cachorro")
animais.append("papagaio")

#removendo item da lista
animais.remove("escorpião")

#removendo item ESPECÍFICO da lista (cachorro)
animais.pop(4)
#remove ultimo item da lista ANIMAIS.POP()

#substituindo item 2 por "perry"
animais[2] = "Perry"

#percorrendo a lista  (lista de loops)
for animal in animais:
    if animal == "Perry":
        print("Oh não! é o perry, O ornitorrinco")
    else:
        print(f"Eu amo {animal}")


