#1.Lista dublu inlantuita

def creare_nod_lista(data):
    return {'data': data, 'prev': None, 'next': None}

def push_front(lista, data): #pune elemente la stanga
    nou = creare_nod_lista(data)
    head, tail = lista[0], lista[1]

    if not head:
        lista[0] = lista[1] = nou
    else:
        nou['next'] = head
        head['prev'] = nou
        lista[0] = nou

def push_back(lista, data): #pune elemente la dreapta
    nou = creare_nod_lista(data)
    head, tail = lista[0], lista[1]

    if not tail:
        lista[0] = lista[1] = nou
    else:
        nou['prev'] = tail
        tail['next'] = nou
        lista[1] = nou

def inserare_element(lista, k, data):
    if k == 0:
        push_front(lista, data)
        return

    curent = lista[0]
    for _ in range(k-1):
        if curent is None:
            raise IndexError("Indexul depaseste numarul de elemente") #daca k este in afara lungimii listei fortez sa iasa din functie
        curent = curent['next']

    if curent is None or curent == lista[1]: #daca am ajuns la finalul listei facem direct push_back
        push_back(lista, data)
    else:
        nou = creare_nod_lista(data)
        nou['next'] = curent['next']
        nou['prev'] = curent
        curent['next']['prev'] = nou
        curent['next'] = nou

def cautare(lista, data):
    curent = lista[0]
    pozitie = 0
    while curent:
        if curent['data'] == data:
            print(f"Elementul {data} a fost gasit la pozitia {pozitie}")
            return True
        curent = curent['next']
        pozitie += 1
    print(f"Elementul {data} nu exista in lista")
    return False

def stergere_pozitie(lista, k): #stergerea elementului de pe pozitia k
    if lista[0] is None:
        raise IndexError("Lista este goala")

    curent = lista[0]
    if k == 0:
        lista[0] = curent['next'] #daca mai este un elem devine direct None si ramane ca tailul sa fie schimbat cu None
        if lista[0] is None:
            lista[0]['prev'] = None
        else:
            lista[1] = None #facem tailul None pentru a goli lista de tot
        return True

    for _ in range(k):
        curent = curent['next']
        if curent is None:
            raise IndexError("Indexul depaseste numarul de elemente") #acelasi caz ca la inserare mai sus

    curent['prev']['next'] = curent['next']

    if curent['next'] is not None:
        curent['next']['prev'] = curent['prev']
    else: #in cazul in care curent a fost ultimul nod, curent prev va deveni tail
        lista[1] = curent['prev']

    return True

def stergere(lista, data):
    curent = lista[0]
    while curent:
        if curent['data'] == data:
            if curent['prev']:
                curent['prev']['next'] = curent['next']
            else: #daca nu exista element in spate inseamna ca elementul cautat e chiar headul
                lista[0] = curent['next'] #practic stergem elemntul curent si nextul sau devine headul nou

            #verificare si pt daca elementul curent e tail
            if curent['next']:
                curent['next']['prev'] = curent['prev']
            else:
                lista[1] = curent['prev']
            return True
        curent = curent['next']
    return False

def afisare_lista(lista):
    curent = lista[0]
    elemente = []
    while curent:
        elemente.append(str(curent['data']))
        curent = curent['next']

    if not elemente:
        print("lista goala")
    else:
        print(" ".join(elemente))

# verificare functionalitate pt lista dublu inlantuita

linked_list = [None, None]

# push_back(linked_list, 10)
# push_front(linked_list, 23)
# push_front(linked_list, 67)
# push_back(linked_list, 89)
# push_front(linked_list, 5)
# push_back(linked_list, 3)
# afisare_lista(linked_list)
#
# inserare_element(linked_list, 2, 30)
# afisare_lista(linked_list)
#
# cautare(linked_list, 89)
#
# stergere_pozitie(linked_list, 2)
# afisare_lista(linked_list)
#
# stergere(linked_list, 67)
# afisare_lista(linked_list)


#2.Heap binar

#formule pentru a calcula indexul nodurilor din heap direct prin functii
def heap_parinte(i):
    return (i-1)//2
def heap_copil_stanga(i):
    return 2*i + 1
def heap_copil_dreapta(i):
    return 2*i + 2

#pentru min-heap

def heapify_down(heap, i): #algoritm heapify pentru a repara structura de heap dupa stergere
    low = i
    stanga = heap_copil_stanga(i)
    dreapta = heap_copil_dreapta(i)

    if stanga < len(heap) and heap[stanga] < heap[low]:
        low = stanga
    if dreapta < len(heap) and heap[dreapta] < heap[low]:
        low = dreapta
    if low != i:
        heap[i], heap[low] = heap[low], heap[i]
        heapify_down(heap, low)

def inserare_heap(heap, data):
    heap.append(data)
    i = len(heap) - 1 #index dupa ce am adaugat elementul
    while i != 0 and heap[heap_parinte(i)] > heap[i]: #merge cat timp nodul nu este radacina iar copilul este mai mic decat parintele
        ind_parinte = heap_parinte(i)
        heap[i], heap[ind_parinte] = heap[ind_parinte], heap[i]
        i = ind_parinte

def cautare_heap(heap, data):
    return data in heap

def stergere_heap(heap, data):
    if data not in heap:
        return False

    ind = heap.index(data)
    ultimul = heap.pop()

    if ind < len(heap):
        heap[ind] = ultimul #"stergerea" elementului prin inlocuire

        if ind > 0 and heap[heap_parinte(ind)] > heap[ind]:
            i = ind
            while i != 0 and heap[heap_parinte(i)] > heap[i]:
                ind_parinte = heap_parinte(i)
                heap[ind_parinte], heap[i] = heap[i], heap[ind_parinte]
                i = ind_parinte
        else:
            heapify_down(heap, ind)
    return True

#verificare functionalitate pt heap binar

# heap = []
# inserare_heap(heap, 5)
# inserare_heap(heap, 10)
# inserare_heap(heap, 12)
# inserare_heap(heap, 37)
# inserare_heap(heap, 20)
# inserare_heap(heap, 11)
# inserare_heap(heap, 3)
# print(heap)
#
# print(cautare_heap(heap, 1))
# print(cautare_heap(heap, 12))
#
# stergere_heap(heap, 3)
# print(heap)
#
# stergere_heap(heap, 12)
# print(heap)


#3.Arbore binar de cautare (BST)

def creare_nod_bst(data):
    return {'data': data, 'left': None, 'right': None}

def inserare_bst_recursiv(nod, data):
    if nod is None:
        return creare_nod_bst(data)

    #left child mereu mai mic si right child mereu mai mare
    #daca nodul este mai mic se trece pe stanga, daca e mai mare se duce pe ramura din dreapta
    if data < nod['data']:
        nod['left'] = inserare_bst_recursiv(nod['left'], data)
    elif data > nod['data']:
        nod['right'] = inserare_bst_recursiv(nod['right'], data)

    return nod

def inserare_bst(bst_ref, data):
    bst_ref[0] = inserare_bst_recursiv(bst_ref[0], data)


def cautare_bst(bst_ref, data):
    curent = bst_ref[0]

    while curent is not None:
        if data == curent['data']:
            return True
        elif data < curent['data']:
            curent = curent['left']
        else:
            curent = curent['right']

    return False

def cautare_minim(nod):
    while nod['left'] is not None:
        nod = nod['left']
    return nod

def cautare_maxim(nod):
    while nod['right'] is not None:
        nod = nod['right']
    return nod


def stergere_bst_recursiv(nod, data):
    if nod is None:
        return None

    if data < nod['data']:
        nod['left'] = stergere_bst_recursiv(nod['left'], data)
    elif data > nod['data']:
        nod['right'] = stergere_bst_recursiv(nod['right'], data)
    else: #am gasit nodul care trb sters
        if nod['left'] is None:
            return nod['right']
        if nod['right'] is None:
            return nod['left']

        succesor = cautare_minim(nod['right'])
        nod['data'] = succesor['data']
        nod['right'] = stergere_bst_recursiv(nod['right'], succesor['data'])

    return nod

def stergere_bst(bst_ref, data):
    bst_ref[0] = stergere_bst_recursiv(bst_ref[0], data)


def inorder(nod):
    if nod is None:
        return []
    return inorder(nod['left']) + [nod['data']] + inorder(nod['right'])
    #[nod['data']] pentru a transforma nodurile pe care le concatenam la lista intr o lista


def afisare_bst(bst_ref):
    print(inorder(bst_ref[0]))

#verificare functionalitate pt BST
bst = [None]

inserare_bst(bst, 4)
inserare_bst(bst, 6)
inserare_bst(bst, 10)
inserare_bst(bst, 30)
inserare_bst(bst, 12)
inserare_bst(bst, 47)
inserare_bst(bst, 5)
inserare_bst(bst, 11)
afisare_bst(bst)

print(cautare_bst(bst, 32))
print(cautare_bst(bst, 12))

print(f"Minimul este {cautare_minim(bst[0])['data']}")
print(f"Maximul este {cautare_maxim(bst[0])['data']}")

stergere_bst(bst, 5)
afisare_bst(bst)