import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as B, ez_home, data_elisa
ez_home.install()
B.build_company(data_elisa.elisa)
