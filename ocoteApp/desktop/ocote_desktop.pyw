if __name__ == "__main__":
    try:
        import time

        started = time.monotonic()
        import sys
        import os
        from pathlib import Path

        sys.dont_write_bytecode = True
        os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
        directory = Path(__file__).resolve().parent
        sys.path.insert(0, str(directory))
        from bootstrap import startup_log, verify_launcher

        startup_log("LAUNCHER_BOOT", started, occurred=started)
        verify_launcher(directory.parent)
        startup_log("ENTRY_VERIFIED", started)
        from launcher import main

        main(started=started)
    except Exception:
        import ctypes

        ctypes.windll.user32.MessageBoxW(
            None,
            "No se pudo abrir OCOTE. Revisa la integridad del instalador y sus permisos.",
            "OCOTE",
            0x10,
        )
