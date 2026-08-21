import requests

DOIS = [
    "10.3390/math10132156",
    "10.7717/peerj-cs.340",
    "10.1080/24751839.2021.1874252",
    "10.1007/s42521-023-00089-7",
    "10.3389/frai.2025.1559900",
    "10.1016/j.irfa.2022.102183",
    "10.1142/S2424786325500112",
]

for doi in DOIS:
    url = f"https://api.crossref.org/works/{doi}"
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    m = r.json()["message"]
    year = m.get("issued", {}).get("date-parts", [[None]])[0][0]
    title = (m.get("title") or [""])[0]
    journal = (m.get("container-title") or [""])[0]
    authors = m.get("author", [])
    author_text = "; ".join(
        [f"{a.get('family', '')}, {a.get('given', '')}".strip(", ") for a in authors[:4]]
    )

    print(doi)
    print(f"  {year} | {journal}")
    print(f"  {title}")
    print(f"  {author_text}")
    print()
