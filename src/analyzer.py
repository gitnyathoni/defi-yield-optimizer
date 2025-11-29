import requests
DEFILLAMA = "https://yields.llama.fi"
def get_pools():
    return requests.get(f"{DEFILLAMA}/pools").json()["data"]
def best_apy(token_symbol):
    pools = get_pools()
    relevant = [p for p in pools if token_symbol.upper() in p.get("symbol","")]
    return sorted(relevant, key=lambda x: x.get("apy",0), reverse=True)[:5]
add flash loan arbitrage
