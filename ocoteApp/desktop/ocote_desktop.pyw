if __name__ == "__main__":
    try:
        import sys
        from pathlib import Path

        directory = Path(__file__).resolve().parent
        sys.path.insert(0, str(directory))
        from bootstrap import activate_bundle

        activate_bundle(directory.parent)
        from launcher import main

        main()
    except Exception:
        import ctypes

        ctypes.windll.user32.MessageBoxW(
            None,
            "No se pudo abrir OCOTE. Revisa la integridad del instalador y sus permisos.",
            "OCOTE",
            0x10,
        )
