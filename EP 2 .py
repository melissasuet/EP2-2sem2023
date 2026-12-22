import time 
import copy

def ImprimaMatriz(mat):#imprime sudoku
 if mat == "não inteiro": return "o sudoku é inválido"
 for l in range(9):
     for c in range(9):
         print (mat[l][c], end="  ")
     print()

def TestaNumero(i): #verifica se o número é inteiro entre 1 e 9, e mantém os '0'
    try:
        int(i)
    except:
        return "não inteiro"
    num = int(i)
    if num == 0: return '0' 
    if 1 <= num <= 9:
        return num
    return "número inválido"

def LeiaMatrizLocal(NomeArquivo):  # retorna a matriz lida ou [] se houver algum erro
 # abrir o arquivo para leitura
 try:
     arq = open(NomeArquivo, "r")
 except:
     return "erro ao abrir o arquivo" # retorna lista vazia se deu erro
 # inicia matriz Sudoku a ser lida: 9 linhas x 9 colunas
 mat = [[] for k in range(9)]
 # ler cada uma das linhas do arquivo
 c = 0
 for linha in arq:
     v = linha.split()# elementos separados por espaços
     for i in v:  
         if TestaNumero(i) == "não inteiro" or TestaNumero(i) == "número inválido": return "não inteiro" #verifica
         mat[c].append(TestaNumero(i))
     c = c+1
 arq.close()
 return mat

def Coluna(mat,c): #encontra a coluna
 coluna = []
 for m in range(9):
     coluna.append(mat[m][c])
 return coluna

def Quadrado3(mat,f,g): # quando l está na 3 linha do quadrado
 q = []
 for m in range(-2,1,1):
     for n in range(3):
         if mat[f+m][g+n] in q: continue
         q.append(mat[f+m][g+n]) 
 return q

def Quadrado2(mat,f,g): # quando l está na 2 linha do quadrado
 q = []
 for m in range(-1,2,1):
     for n in range(3):
         if mat[f+m][g+n] in q: continue
         q.append(mat[f+m][g+n]) 
 return q

def Quadrado1(mat,f,g): # quando l está na 1 linha do quadrado
 q = []
 for m in range(3):
     for n in range(3):
         if mat[f+m][g+n] in q: continue
         q.append(mat[f+m][g+n]) 
 return q

def ExcluiPossibilidades(lista, pos): #exclui de pos os numeros que uma lista genérica tem em comum
 for m in lista:
     if m in pos:
        pos.remove(m)
     else: continue
 return pos 

def DefineCandidatos(mat,l,c): # define os candidatos de uma casa
 pos = [1,2,3,4,5,6,7,8,9]
 coluna = Coluna(mat,c)
 linha = mat[l]
 ExcluiPossibilidades(linha,pos)
 ExcluiPossibilidades(coluna,pos)
 if c in [0,1,2]: g = 0
 elif c in [3,4,5]: g = 3
 elif c in [6,7,8]: g = 6
 if l in [0,3,6]: q = Quadrado1(mat,l,g)
 elif l in [1,4,7]: q = Quadrado2(mat,l,g)
 elif l in [2,5,8]: q = Quadrado3(mat,l,g)
 ExcluiPossibilidades(q,pos)
 return pos

def VerificaRepetiçao(lista):#verifica se a lista não tem repetições e se há '0'
    suporte = []
    for k in lista:
         if k == '0': return False
         if k in suporte: return False
         suporte.append(k)
    if suporte == lista: return True

#funções da TestaMatrizPreenchida()
def VerificaLinha(MAT,L):
    linha = MAT[L]
    if VerificaRepetiçao(linha): return True
    return False
def VerificaColuna(MAT,C):
    coluna = Coluna(MAT,C)
    if VerificaRepetiçao(coluna): return True
    return False
def VerificaQuadrado(MAT):
    for i in range(0,9,3):
         for j in range(0,9,3):
             q = Quadrado1(MAT,i,j)
             if VerificaRepetiçao(q): return True
             return False
   
def TestaMatrizPreenchida(MAT):# verifica se o sudoku preenchido está correto
 for i in range(9):
    if VerificaLinha(MAT,i) and VerificaColuna(MAT,i): continue
    else: return False
 if VerificaQuadrado(MAT): return True
 return False



contador = 0

def Sudoku(mat,i,k):
 global contador
 if k == 9: #quando termina a linha
    i = i + 1
    k = 0

 if i == 9:
    return True
 
 elif mat[i][k] == '0':
     pos = DefineCandidatos(mat,i,k)  
     if pos == []: return False #se não tem pos devolve False e volta p/ o for(das pos anteriores)
     
     for p in pos: #pega dentro da lista de pos
         nova = copy.deepcopy(mat)
         nova[i][k] = p       # preenche a casa em uma nova matriz
         res = Sudoku(nova,i,k+1)
         if res is False: continue
         else:
             if TestaMatrizPreenchida(nova) is True:
                 contador = contador + 1
                 print()
                 print("* * * * Solução ",contador, "* * * *")
                 ImprimaMatriz(nova)
 else:
     res = Sudoku(mat,i,k+1)
     if res is True: 
         return True
     if res is False: return False
    

               

def main():
 while True:
     n = input("nome do arq: ")
     if n == "fim": break
     L = LeiaMatrizLocal(n)
     while L == "não inteiro" or L == "erro ao abrir o arquivo": 
        n = input("Erro, sudoku inválido ou erro ao abrir arquivo. Digite um outro arquivo:")
        if n == "fim": 
           break
        L = LeiaMatrizLocal(n)
     if n == "fim": break
     print("* * * Matriz Principal * * *")
     ImprimaMatriz(L)
     tempo1 = time.perf_counter()
     global contador
     contador = 0
     Sudoku(L,0,0)
     if contador == 0 and Sudoku(L,0,0) is None: print("Sudoku inválido, entre com outro")
     tempo2 = time.perf_counter()
     tempo_decorrido = tempo2 - tempo1
     print()
     print("* * * Tempo:",tempo_decorrido)
     m = input("se deseja finalizar digite fim, se não digite qualquer coisa: ")
     if m == "fim": break
 
main()


