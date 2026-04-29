# Je crée le plateau
board = []

# Je crée les cases vides
empty_case = " "

# Je remplis le plateau avec  les 9 cases vides
for i in range(9):
	board.append(empty_case)


symbols = ("❌", "⭕")

# Je dit a mon code que le premier joueurs commence avec ❌
player = symbols[0]

# Je fait en sorte que mon plateau fasse un 3x3
def display_board():
	for i in range(9):
		print("|", board[i], end=" ")
		
		if i % 3 == 2:
			print("|")
			print(" ----+----+----") #Je rajoute des séparateur entre chaque case

while True:
	display_board()

	# Au tout début j'avais écris "print(board)" pour afficher la liste, mais comme ca l'afficher en brut et non en 3x3, je l'ai enlevé 

	# le joueur choisi la case
	choose_player = 0

	# Si sont choix est en dessous de 1 ou au dessus de 9, ou si la case est déjá prise, on redemande
	while choose_player < 1 or choose_player > 9 or board[choose_player - 1] != empty_case:
		choose_player = int(input("Enter a case between 1 and 9 : "))

	
	# Je fait en sorte que quand il choisisse un nombre, ca fasse -1 parce que les listes commencent à 0 en Python
	board[choose_player - 1] = player

	# J'écris tout les combinaison possible dans le morpions
	if empty_case != board[0] == board[1] == board[2] \
	or empty_case != board[3] == board[4] == board[5] \
	or empty_case != board[6] == board[7] == board[8] \
	or empty_case != board[0] == board[3] == board[6] \
	or empty_case != board[1] == board[4] == board[7] \
	or empty_case != board[2] == board[5] == board[8] \
	or empty_case != board[0] == board[4] == board[8] \
	or empty_case != board[2] == board[4] == board[6]:
		print("The player", player, "wins!")
		display_board()
			# Si toutes les cases sont remplies c'est un match nul
	if empty_case not in board:
		print("Draw!")
		again = input("Play again? (y/n) : ")
		if again == "y":
			board.clear()
			for i in range(9):
				board.append(empty_case)
			player = symbols[0]
			continue
		else:
			break

		#Le logiciel demande si les jouers veulent refaire une partie
		again = input("Play again? (y/n) : ")
		if again == "y":
			# on remet le plateau à zéro
			board.clear()
			for i in range(9):
				board.append(empty_case)
			player = symbols[0]
			continue
		else:
			break



	# Je change les symboles des joueurs,si c'était ❌ c'est maintenant ⭕ et vice-versa
	player = symbols[1] if player == symbols[0] else symbols[0]
	