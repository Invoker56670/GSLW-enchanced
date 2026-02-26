# 🚀 GWSL Enhanced (GSLW-Optimized)

**An optimized, stable, and high-performance X-Server automation tool for WSL and SSH.**

GWSL Enhanced is a rebuilt version of the original GWSL project, specifically tailored to fix long-standing deployment issues and optimize runtime performance. This repository provides a seamless way to run graphical Linux applications on Windows 10 and 11 without the overhead of manual configuration.

---

## 🛠️ Key Enhancements in this Version

Unlike the legacy versions, this "Enhanced" edition includes:

* **Fixed Installation Logic:** I have completely removed the "bad UK version" changes and region-locked bugs that previously broke the installation toolchain.
* **Code Optimization:** Refined the core service and dashboard logic to reduce CPU usage and improve UI responsiveness.
* **Global Dependency Management:** A simplified installation flow that ensures all Python dependencies are correctly mapped and available system-wide.
* **Automated Deployment:** A one-line build-and-deploy command that handles the heavy lifting of moving binaries to the local AppData environment.

---

## 🚀 Installation & Quick Start

Follow these steps to set up GWSL Enhanced on your machine.

### 1. Clone the Repository
```bash
git clone https://github.com/Invoker56670/GSLW-enchanced.git
cd GWSL-Enchanced
```

### 2. Install Dependencies Globally
It is highly recommended to use `python -m pip` to ensure the packages are installed to the correct Python path:
```bash
python -m pip install pygame pywin32 winshell Pillow imtools keyboard pyinstaller pyxdg psutil
```

### 3. Build and Deploy
This command will build the project using PyInstaller and deploy the necessary files to your `%AppData%` folder for immediate use:
```bash
python build.py && cd dist && for /d %i in (GWSL_*) do if /i not "%~nxi"=="GWSL_service" xcopy "%i\*" "%AppData%\GWSL" /E /H /C /I
```

---

## 🏗️ Program Architecture

The following breakdown describes the core components of the GWSL Enhanced engine:

| File | Description |
| :--- | :--- |
| **manager.py** | The main GWSL Dashboard and User Interface. |
| **main.py** | The core background service that manages the X-Server. |
| **animator.py** | Handles smooth transitions and animations for the UI. |
| **blur.py** | Implements the Windows Acrylic/Blur effect on dashboard windows. |
| **wsl_tools.py** | Optimized utilities for interacting with the WSL subsystem. |
| **GWSL_ssh.py** | GUI components for managing SSH-based graphical connections. |
| **OpticUI.py** | A custom graphics library built specifically for the GWSL experience. |
| **build.py** | The automation script used to compile and package the software. |

---

## 📋 Requirements

* **OS:** Windows 10/11 with WSL1 or WSL2 enabled.
* **Python:** 3.7+
* **Graphics:** Pygame 2.0 or higher is required for the dashboard GUI.

---

## 🤝 Credits & Licensing

This project is a standalone enhancement of the original GWSL project.

* **Original Project:** Opticos ([Website](https://opticos.github.io/gwsl/))
* **Modified & Optimized by:** [Aryan Roy (Invoker56670)](https://github.com/Invoker56670)

For details on third-party licenses (such as VCXSRV and PuTTY), please refer to `assets/licenses.txt`.

---

## ⭐ Support the Project

If this version helped you fix your installation issues or improved your WSL workflow, consider giving the repository a star on GitHub!

**GitHub Repo:** [https://github.com/Invoker56670/GSLW-enchanced](https://github.com/Invoker56670/GSLW-enchanced)