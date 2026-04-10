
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
	pass	

def make_list_of_free_fields(board):
	# La funcion examina el tablero y construye una lista de todos los cuadros vacios. 
    	# La lista esta compuesta por tuplas, cada tupla es un par de numeros que indican la fila y columna.
	lista = []
	for i in range(len(board)):
		for j in range(len(board[i])):
			if board[i][j] != 'X' or board[i][j] != "O":
				tup = (i, j)
				lista.append(tup)
	return lista			
	
def victory_for(board, sign):
	# La funcion analiza el estatus del tablero para verificar si 
	# el jugador que utiliza las 'O's o las 'X's ha ganado el juego.
	pass

def draw_move(board):
	# La funcion dibuja el movimiento de la maquina y actualiza el tablero.
	pass

tablero = [
	[1, 2, 3],
	[4, 5, 6], 
	[7, 8, 9]]

tablero[1][1] = 'X'


display_board(tablero)
lista_libres = make_list_of_free_fields(tablero)
print(lista_libres)

