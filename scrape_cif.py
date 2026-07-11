import requests

def download_pdb(pdb_id):
    url = f"https://files.rcsb.org/download/{pdb_id}.cif"

    response = requests.get(url)
    response.raise_for_status()

    with open(f"{pdb_id}.cif", "w") as f:
        f.write(response.text)

    return f"{pdb_id}.cif"
