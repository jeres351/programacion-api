from presentacion.menu_api import menu_principal

if __name__ == "__main__":
    try:
        menu_principal()
    except (KeyboardInterrupt, EOFError):
        print("\nHasta pronto.")