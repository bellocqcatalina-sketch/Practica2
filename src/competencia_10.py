rounds = [
    {
        'theme': 'Entrada',
        'scores': {
            'Valentina': {'judge_1': 8, 'judge_2': 7, 'judge_3': 9},
            'Mateo': {'judge_1': 7, 'judge_2': 8, 'judge_3': 7},
            'Camila': {'judge_1': 9, 'judge_2': 9, 'judge_3': 8},
            'Santiago': {'judge_1': 6, 'judge_2': 7, 'judge_3': 6},
            'Lucia': {'judge_1': 8, 'judge_2': 8, 'judge_3': 8},
        }
    },
    {
        'theme': 'Plato principal',
        'scores': {
            'Valentina': {'judge_1': 9, 'judge_2': 9, 'judge_3': 8},
            'Mateo': {'judge_1': 8, 'judge_2': 7, 'judge_3': 9},
            'Camila': {'judge_1': 7, 'judge_2': 6, 'judge_3': 7},
            'Santiago': {'judge_1': 9, 'judge_2': 8, 'judge_3': 8},
            'Lucia': {'judge_1': 7, 'judge_2': 8, 'judge_3': 7},
        }
    },
    {
        'theme': 'Postre',
        'scores': {
            'Valentina': {'judge_1': 7, 'judge_2': 8, 'judge_3': 7},
            'Mateo': {'judge_1': 9, 'judge_2': 9, 'judge_3': 8},
            'Camila': {'judge_1': 8, 'judge_2': 7, 'judge_3': 9},
            'Santiago': {'judge_1': 7, 'judge_2': 7, 'judge_3': 6},
            'Lucia': {'judge_1': 9, 'judge_2': 9, 'judge_3': 9},
        }
    },
    {
        'theme': 'Cocina internacional',
        'scores': {
            'Valentina': {'judge_1': 8, 'judge_2': 9, 'judge_3': 9},
            'Mateo': {'judge_1': 7, 'judge_2': 6, 'judge_3': 7},
            'Camila': {'judge_1': 9, 'judge_2': 8, 'judge_3': 8},
            'Santiago': {'judge_1': 8, 'judge_2': 9, 'judge_3': 7},
            'Lucia': {'judge_1': 7, 'judge_2': 7, 'judge_3': 8},
        }
    },
    {
        'theme': 'Final libre',
        'scores': {
            'Valentina': {'judge_1': 9, 'judge_2': 8, 'judge_3': 9},
            'Mateo': {'judge_1': 8, 'judge_2': 9, 'judge_3': 8},
            'Camila': {'judge_1': 7, 'judge_2': 7, 'judge_3': 7},
            'Santiago': {'judge_1': 9, 'judge_2': 9, 'judge_3': 9},
            'Lucia': {'judge_1': 8, 'judge_2': 8, 'judge_3': 7},
        }
    }
]

def puntaje_por_ronda(puntajes): #puntajes: diccionario de los 3 jueces de un solo participante
    return sum(puntajes.values())

def ganador_por_ronda(puntajes_tot): #puntajes_tot: diccionario con puntaje total de cada participante en una ronda
    return max(puntajes_tot, key=lambda nombre:puntajes_tot[nombre])

def imprimir_por_ronda(num,tema,puntajes_ronda,puntaje_final,ganador, lista_ordenada):
    print(f"\nRonda {num} - {tema}:")
    print(f"  Ganador:{ganador} ({puntajes_ronda[ganador]} pts)" )
    print(f"\n{'Cocinero':<12} {'Pts Ronda':>11} {'Pts Acumulados':>10}")
    print("-" * 36)

    for nombre in lista_ordenada:
        print(f"{nombre:<12} {puntajes_ronda[nombre]:>8} {puntaje_final[nombre]:>10}")
    
    print("-" * 36)


def imprimir_TablaFinal(rounds,puntaje_final,rondas_ganadas,mejor_ronda,lista_ordenada):
    print("Tabla de posiciones final:")
    print(f"\n{'Cocinero':<12} {'Puntaje':>12} {'Rondas Ganadas':>9} {'Mejor Ronda':>9} {'Promedio':>9}")
    print("-" * 64)

    for nombre in lista_ordenada:
        promedio= puntaje_final[nombre]/ len(rounds)
        print(f"{nombre:<12} {puntaje_final[nombre]:>9} {rondas_ganadas[nombre]:>9} {mejor_ronda[nombre]:>13} {promedio:>13}")
    print("-"*64)


def competir (rounds):
    participantes= list(rounds[0]['scores'].keys())
    puntaje_final= {nombre:0 for nombre in participantes}
    rondas_ganadas= {nombre:0 for nombre in participantes}
    mejor_ronda= {nombre:0 for nombre in participantes}

    for i in range (len(rounds)):
        ronda= rounds[i]
        num=i+1 #+1 para que empiece en 1 y no 0
        tema= ronda['theme']

        puntajes_ronda={} #creamos un diccionario vacio
        for nombre, jueces in ronda['scores'].items():
            puntajes_ronda[nombre]=puntaje_por_ronda(jueces) #puntaje de todos los participantes en esa ronda
        
        for nombre in participantes:
            puntaje_final[nombre] += puntajes_ronda[nombre]
            if (puntajes_ronda[nombre]>mejor_ronda[nombre]):
                mejor_ronda[nombre] = puntajes_ronda[nombre] #puntaje mas alto que tuvo cada participante en una ronda
        
        ganador= ganador_por_ronda(puntajes_ronda)
        rondas_ganadas[ganador]+=1

        lista_ordenada=sorted (puntaje_final, key= lambda nombre: puntaje_final[nombre], reverse=True)
        imprimir_por_ronda(num,tema,puntajes_ronda,puntaje_final,ganador,lista_ordenada)
    imprimir_TablaFinal(rounds, puntaje_final, rondas_ganadas, mejor_ronda, lista_ordenada)

if __name__ == "__main__":
    competir(rounds)