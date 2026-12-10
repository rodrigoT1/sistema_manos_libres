# main.py
# Punto de entrada principal del Sistema Inteligente de Asistencia (S.I.A.)

import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
os.environ["GLOG_minloglevel"] = "3"
os.environ["ABSL_MIN_LOG_LEVEL"] = "3"
import warnings
warnings.filterwarnings("ignore")

import tkinter as tk

# Silenciar mensajes nativos C++ de TensorFlow Lite / MediaPipe al importar
_devnull = os.open(os.devnull, os.O_WRONLY)
_stderr_fd = os.dup(2)
os.dup2(_devnull, 2)
try:
    from gui.interfaz import Aplicacion
finally:
    os.dup2(_stderr_fd, 2)
    os.close(_devnull)
    os.close(_stderr_fd)


def main():
    root = tk.Tk()
    app = Aplicacion(root)
    try:
        root.mainloop()
    except KeyboardInterrupt:
        app.cerrar()


if __name__ == "__main__":
    main()