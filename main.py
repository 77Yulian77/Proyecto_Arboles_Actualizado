from controller.controlador_proyecto import ControladorProyecto

def main():
    """Punto de entrada principal del proyecto."""
    controlador = ControladorProyecto()
    controlador.ejecutar_proyecto_completo()

if __name__ == "__main__":
    main()