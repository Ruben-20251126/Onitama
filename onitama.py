import os

class Onitama:
    def __init__(self):
        # Tablero 5x5: 'M'=Maestro, 'd'=discípulo (J1 mayúsculas, J2 minúsculas)
        self.tablero = [
            ['d', 'd', 'm', 'd', 'd'],
            ['.', '.', '.', '.', '.'],
            ['.', '.', '.', '.', '.'],
            ['.', '.', '.', '.', '.'],
            ['D', 'D', 'M', 'D', 'D']
        ]
        self.turno = 1  
        
        # DICCIONARIO CORREGIDO:
        # El primer número es FILA (Positivo = Adelante, Negativo = Atrás)
        # El segundo número es COLUMNA (Positivo = Derecha, Negativo = Izquierda)
        self.cartas = {
            "TIGRE": [(2, 0), (-1, 0)],           # 2 adelante O 1 atrás
            "DRAGON": [(1, -2), (1, 2), (-1, -1), (-1, 1)], 
            "RANA": [(1, -1), (0, -2), (-1, 1)]  
        }

    def imprimir_tablero(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\n--- ONITAMA CONSOLE EDITION ---")
        print("    0   1   2   3   4")
        for i, fila in enumerate(self.tablero):
            print(f"{i} | " + " | ".join(fila) + " |")
        print("------------------------------")
        print(f"Turno del Jugador: {self.turno} (J1: Mayúsculas, J2: Minúsculas)")

    def mover(self, f_origen, c_origen, f_destino, c_destino, carta_nom):
        if carta_nom not in self.cartas:
            return False, "Esa carta no existe."

        # 1. Validar que la pieza sea del jugador actual
        pieza = self.tablero[f_origen][c_origen]
        if self.turno == 1 and pieza not in ['D', 'M']:
            return False, "No es tu pieza (J1 usa Mayúsculas)."
        if self.turno == 2 and pieza not in ['d', 'm']:
            return False, "No es tu pieza (J2 usa minúsculas)."

        # 2. Calcular movimiento relativo (Normalizado por dirección)
        direccion = -1 if self.turno == 1 else 1
        delta_f = (f_destino - f_origen) * direccion
        delta_c = (c_destino - c_origen) * direccion

        # 3. Verificar si el movimiento existe en la carta
        if (delta_f, delta_c) in self.cartas[carta_nom]:
            self.tablero[f_destino][c_destino] = pieza
            self.tablero[f_origen][c_origen] = "."
            self.turno = 2 if self.turno == 1 else 1
            return True, "¡Movimiento exitoso!"
        
        return False, f"El {carta_nom} no permite mover a esa posición relativa."

if __name__ == "__main__":
    juego = Onitama()
    while True:
        juego.imprimir_tablero()
        print(f"Cartas: {list(juego.cartas.keys())}")
        try:
            fo = int(input("Fila origen: "))
            co = int(input("Col origen: "))
            fd = int(input("Fila destino: "))
            cd = int(input("Col destino: "))
            c = input("Carta: ").upper()
            
            exito, msg = juego.mover(fo, co, fd, cd, c)
            if not exito: 
                input(f"Error: {msg} (Presiona Enter para reintentar)")
        except:
            input("Entrada inválida. Usa números del 0 al 4. (Enter para continuar)")