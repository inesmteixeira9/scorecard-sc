
from pathlib import Path
import nbformat
import os

import logging
logging.basicConfig(level=logging.DEBUG)

def save_cleaned_notebook(notebook_path):
    """Save notebook with suffix '_with_outputs.ipynb' and clear outputs in the original notebook.

    Args:
        notebook_path (str or Path): Path to the notebook file.
    """
    notebook_path = Path(notebook_path)
    if not notebook_path.exists() or notebook_path.suffix != '.ipynb':
        logging.error(f"{notebook_path} is not a valid notebook file.")
        return

    # Load the notebook
    with notebook_path.open('r', encoding='utf-8') as f:
        nb = nbformat.read(f, as_version=4)

    # Save the notebook again with '_with_outputs.ipynb' suffix
    output_path = notebook_path.with_name(notebook_path.stem + '_with_outputs.ipynb')
    with output_path.open('w', encoding='utf-8') as f:
        nbformat.write(nb, f)
    logging.info(f"Saved cleaned notebook with outputs suffix: {output_path}")

    # Clear outputs
    for cell in nb.cells:
        if cell.cell_type == 'code':
            cell.outputs = []
            cell.execution_count = None

    # Save cleared notebook back to original path (overwrite original)
    with notebook_path.open('w', encoding='utf-8') as f:
        nbformat.write(nb, f)


    logging.info(f"Cleared outputs and saved original notebook: {notebook_path}")

for filename in os.listdir('notebooks/'):
    if filename.endswith('.ipynb') and not filename.endswith('_with_outputs.ipynb'):
        full_path = os.path.join('notebooks/', filename)
        save_cleaned_notebook(full_path)