# Python Virtual Environments and Package Management

A Python project may depend on external packages. Different projects can require different versions of the same package. Installing every dependency into one shared Python environment can cause version conflicts.

A virtual environment provides an isolated Python environment for a particular project. Packages installed inside that environment are separated from packages in other environments.

Python includes the `venv` module for creating virtual environments.

On Windows, a virtual environment can be created with:

```powershell
python -m venv .venv
```

It can be activated in PowerShell with:

```powershell
.venv\Scripts\Activate.ps1
```

After activation, package installation commands normally target that environment.

The `pip` tool installs and manages Python packages from package indexes.

```powershell
python -m pip install requests
```

A project can record its dependencies so that another developer can install the packages needed to run it.

For example, a requirements file can be installed using:

```powershell
python -m pip install -r requirements.txt
```

Virtual environments should generally not be committed to Git because they contain machine-specific files and installed packages. Instead, commit project configuration and dependency information.

A reproducible setup documents the Python version, required packages, and commands needed to create the environment.

Virtual environments improve project isolation and reduce dependency conflicts, especially when a developer works on multiple Python applications.

## Source

Official Python 3.13 Tutorial:
https://docs.python.org/3.13/tutorial/venv.html
