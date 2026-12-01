if __name__ == "__main__":
    try:
        from launcher import main

        main()
    except Exception:
        import ctypes

        ctypes.windll.user32.MessageBoxW(
            None,
            "No se pudo abrir OCOTE. Revisa Python 3.12 con tkinter y los permisos de la instalacion.",
            "OCOTE",
            0x10,
        )