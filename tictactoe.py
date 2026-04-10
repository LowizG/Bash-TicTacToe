import random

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
	
def victory_for(board, sign):
	# La funcion analiza el estatus del tablero para verificar si 
	# el jugador que utiliza las 'O's o las 'X's ha ganado el juego.
	pass

def draw_move(board):
	# La funcion dibuja el movimiento de la maquina y actualiza el tablero.
	#print(random.randrange(1, 10))
	eleccion = random.randrange(1, 10)
	if diccionario[str(eleccion)] in make_list_of_free_fields(board):
		x, y = diccionario[str(eleccion)]
		board[x][y] = 'X'
		print("Eleccion de la maquina: ", eleccion)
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

display_board(tablero)
enter_move(tablero)
display_board(tablero)
draw_move(tablero)
display_board(tablero)
enter_move(tablero)
display_board(tablero)
draw_move(tablero)
display_board(tablero)
enter_move(tablero)
display_board(tablero)
draw_move(tablero)
display_board(tablero)
enter_move(tablero)
display_board(tablero)
draw_move(tablero)
display_board(tablero)
enter_move(tablero)
display_board(tablero)
draw_move(tablero)


