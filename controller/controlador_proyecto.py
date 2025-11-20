from model.analisis_comparativo import lanzar_desafio_super_arboles
from model.arbol_binario_busqueda import BowserArbolBinario
from model.arbol_rojo_negro import MarioArbolRojoNegro
from view.interfaz_usuario import (
    mostrar_bienvenida_super_arboles,
    mostrar_resultado_super_arboles,
    mostrar_menu_interactivo,
    obtener_datos_usuario
)
import time

class ControladorProyecto:
    """
    Controlador principal del proyecto "Super Árboles Bros".
    Implementa el patrón MVC y permite análisis automático/manual.
    """
    def __init__(self):
        self.bowser_interactivo = BowserArbolBinario()
        self.mario_interactivo = MarioArbolRojoNegro()

    def _insertar_en_abb(self, valores):
        """Inserta valores en Bowser (ABB) y muestra rendimiento."""
        print("\n Insertando en Bowser (ABB)...")
        tiempos = []
        for v in valores:
            inicio = time.perf_counter()
            self.bowser_interactivo.tragar_hongo(v)
            fin = time.perf_counter()
            tiempo = fin - inicio
            tiempos.append(tiempo)
            print(f"  → {v} insertado en {tiempo:.6f} segundos")
        print("Árbol actual (por niveles):", self.bowser_interactivo.recorrer_por_niveles())
        self._mostrar_grafica_manual(valores, tiempos, "Bowser (ABB)")

    def _insertar_en_arn(self, valores):
        """Inserta valores en Mario (ARN) y muestra rendimiento."""
        print("\n Insertando en Mario (ARN)...")
        tiempos = []
        for v in valores:
            inicio = time.perf_counter()
            self.mario_interactivo.insertar_hongo(v)
            fin = time.perf_counter()
            tiempo = fin - inicio
            tiempos.append(tiempo)
            print(f"  → {v} insertado en {tiempo:.6f} segundos")
        print("Árbol actual (por niveles):", self.mario_interactivo.recorrer_por_niveles())
        self._mostrar_grafica_manual(valores, tiempos, "Mario (ARN)")

    def _mostrar_grafica_manual(self, valores, tiempos, titulo):
        """Muestra gráfica de rendimiento de inserción manual."""
        import matplotlib.pyplot as plt
        plt.figure(figsize=(8, 4))
        plt.plot(valores, tiempos, marker='o', color='black' if 'Bowser' in titulo else 'red')
        plt.title(f"Rendimiento de inserción manual - {titulo}")
        plt.xlabel("Valor insertado")
        plt.ylabel("Tiempo (segundos)")
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.tight_layout()
        plt.show()

    def insercion_interactiva(self):
        """Permite al usuario insertar valores manualmente."""
        valores = obtener_datos_usuario()
        if not valores:
            return
        opcion = mostrar_menu_interactivo()
        if opcion == "1":
            self._insertar_en_abb(valores)
        elif opcion == "2":
            self._insertar_en_arn(valores)
        elif opcion == "3":
            self._insertar_en_abb(valores)
            self._insertar_en_arn(valores)
        else:
            print("[ERROR] Opción no válida.")

    def ejecutar_proyecto_completo(self):
        """Ejecuta el flujo principal del proyecto."""
        mostrar_bienvenida_super_arboles()
        while True:
            print("\n--- Menú Principal ---")
            print("1. Ejecutar análisis comparativo (automático)")
            print("2. Insertar valores manualmente")
            print("3. Salir")
            opcion = input("Elige una opción: ").strip()
            if opcion == "1":
                lanzar_desafio_super_arboles()
                mostrar_resultado_super_arboles()
            elif opcion == "2":
                self.insercion_interactiva()
            elif opcion == "3":
                print("¡Gracias por jugar en el Reino de los Árboles! ")
                break
            else:
                print("Opción no válida.")