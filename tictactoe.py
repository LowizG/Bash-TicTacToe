import random  
import os
import time

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

def display_board(board):
    	# La funcion acepta un parametro el cual contiene el estado actual del tablero
    	# y lo muestra en la consola.
	print("+-------" * 3, "+", sep="")
	for i in range(3):	
		for j in range(3):
			if j != 1:
				print("|       " * 3, "|", sep="")
			else:
				print(f"|   {board[i][j-1]}   ", f"|   {board[i][j]}   ", f"|   {board[i][j+1]}   ", "|", sep="" )
		print("+-------" * 3, "+", sep="")

def enter_move(board):
    	# La funcion acepta el estado actual del tablero y pregunta al usuario acerca de su movimiento,  
    	# verifica la entrada y actualiza el tablero acorde a la decision del usuario.
	try:
		eleccion = int(input("Elige tu movimiento: "))
		if eleccion < 1 or eleccion > 9:
			print("Posicion fuera del tablero...")
			enter_move(board)
		else:
			if diccionario[str(eleccion)] in make_list_of_free_fields(board):
				x, y = diccionario[str(eleccion)]
				board[x][y] = 'O'
				limpiar()
				display_board(board)
				#time.sleep(2)
			else:
				print("Posicion ya usada...")
				enter_move(board)
	except ValueError:
		print("Posicion no valida...")
		enter_move(board)
	return board		

def make_list_of_free_fields(board):
	# La funcion examina el tablero y construye una lista de todos los cuadros vacios. 
    	# La lista esta compuesta por tuplas, cada tupla es un par de numeros que indican la fila y columna.
	lista = []
	for i in range(len(board)):
		for j in range(len(board[i])):
			if board[i][j] != 'X' and board[i][j] != 'O':
				tup = (i, j)
				lista.append(tup)
	return lista			
	
def victory_found(board, sign, turnos):
	# La funcion analiza el estatus del tablero para verificar si 
	# el jugador que utiliza las 'O's o las 'X's ha ganado el juego.
	for i in range(len(board)):
		if board[i][0] == 'X' and board[i][1] == 'X' and board[i][2] == 'X' or board[0][i] == 'X' and board[1][i] == 'X' and board[2][i] == 'X':
			print("VICTORIA DE LA MAQUINA")
			sign = True
		elif board[i][0] == 'O' and board[i][1] == 'O' and board[i][2] == 'O' or board[0][i] == 'O' and board[1][i] == 'O' and board[2][i] == 'O':
			print("VICTORIA DEL USUARIO")
			sign = True
	if board[0][0] == 'X' and board[1][1] == 'X' and board[2][2] == 'X' or board[2][0] == 'X' and board[1][1] == 'X' and board[0][2] == 'X':
		print("VICTORIA DE LA MAQUINA")
		sign = True
	elif board[0][0] == 'O' and board[1][1] == 'O' and board[2][2] == 'O' or board[2][0] == 'O' and board[1][1] == 'O' and board[0][2] == 'O':
		print("VICTORIA DEL USUARIO")
		sign = True
	elif turnos > 8:
		print("EMPATE")
		sign = True
	return sign

def draw_move(board):
	# La funcion dibuja el movimiento de la maquina y actualiza el tablero.
	#print(random.randrange(1, 10))
	eleccion = random.randrange(1, 10)
	if diccionario[str(eleccion)] in make_list_of_free_fields(board):
		x, y = diccionario[str(eleccion)]
		board[x][y] = 'X'
		limpiar()
		display_board(board)
		print("Eleccion de la maquina: ", eleccion)
		time.sleep(1)
		
	else:
		draw_move(board)
	return board	


diccionario = {
	"1": (0,0),
	"2": (0,1),
	"3": (0,2),
	"4": (1,0),
	"5": (1,1),
	"6": (1,2),
	"7": (2,0),
	"8": (2,1),
	"9": (2,2)
	}

tablero = [
	[1, 2, 3],
	[4, 5, 6], 
	[7, 8, 9]]

tablero[1][1] = 'X'
terminado = False
display_board(tablero)
turnos = 1

while terminado == False:
	terminado = victory_found(tablero, terminado, turnos)
	if terminado != True:
		enter_move(tablero)
		turnos += 1
		terminado = victory_found(tablero, terminado, turnos)
	if terminado != True:
		draw_move(tablero)
		turnos += 1



