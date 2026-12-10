#!/bin/bash
set -e

echo "=========================================================="
echo "  S.I.A. PRO - DESPLIEGUE AUTOMATICO EN LINUX"
echo "=========================================================="

# 1. Instalar dependencias del sistema operativo (Ubuntu / Debian / Mint)
if command -v apt-get &> /dev/null; then
    echo "[1/4] Instalando dependencias de sistema (Tkinter, X11, Voz)..."
    sudo apt-get update -y
    sudo apt-get install -y python3-venv python3-pip python3-tk python3-dev scrot xdotool espeak-ng libespeak-ng1 libgl1 libglib2.0-0
elif command -v dnf &> /dev/null; then
    echo "[1/4] Instalando dependencias en Fedora/RHEL..."
    sudo dnf install -y python3-tkinter python3-devel scrot xdotool espeak-ng mesa-libGL
fi

# 2. Crear entorno virtual Python aislado
echo "[2/4] Configurando entorno virtual Python..."
python3 -m venv venv
source venv/bin/activate

# 3. Instalar dependencias Python
echo "[3/4] Instalando librerias de Vision Artificial y Control..."
pip install --upgrade pip
pip install -r requirements.txt

# 4. Ejecutar el sistema
echo "[4/4] Iniciando S.I.A. Pro..."
python3 main.py