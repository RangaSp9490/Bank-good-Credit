import os
from pathlib import Path
import nbformat
from nbclient import NotebookClient

path = Path("Bank_GoodCredit_PR0015_Complete.ipynb")
nb = nbformat.read(path, as_version=4)
required = ["GOODCREDIT_DB_HOST", "GOODCREDIT_DB_PORT", "GOODCREDIT_DB_NAME", "GOODCREDIT_DB_USER", "GOODCREDIT_DB_PASSWORD"]
missing = [name for name in required if not os.environ.get(name)]
if missing:
    raise RuntimeError("Missing runtime database variables: " + ", ".join(missing))
runtime_cell = nbformat.v4.new_code_cell("""import os
os.environ[\"GOODCREDIT_DB_HOST\"] = """ + repr(os.environ["GOODCREDIT_DB_HOST"]) + """
os.environ[\"GOODCREDIT_DB_PORT\"] = """ + repr(os.environ["GOODCREDIT_DB_PORT"]) + """
os.environ[\"GOODCREDIT_DB_NAME\"] = """ + repr(os.environ["GOODCREDIT_DB_NAME"]) + """
os.environ[\"GOODCREDIT_DB_USER\"] = """ + repr(os.environ["GOODCREDIT_DB_USER"]) + """
os.environ[\"GOODCREDIT_DB_PASSWORD\"] = """ + repr(os.environ["GOODCREDIT_DB_PASSWORD"]) + """
""")
nb.cells.insert(4, runtime_cell)
NotebookClient(nb, timeout=1200, kernel_name="python3", resources={"metadata": {"path": str(path.parent.resolve())}}).execute()
nb.cells.pop(4)
nbformat.write(nb, path)
print("Notebook executed and saved with outputs.")
