import sys
import os

# Garante que os imports relativos funcionem ao executar direto
sys.path.insert(0, os.path.dirname(__file__))

from controller.renamer_controller import RenamerController


if __name__ == "__main__":
    app = RenamerController()
    app.run()
