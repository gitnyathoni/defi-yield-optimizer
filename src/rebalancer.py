class Rebalancer:
    def __init__(self, pools): self.pools = pools
    def rebalance(self, current_allocation):
        best = max(self.pools, key=lambda p: p["apy"])
        moves = []
        for k, v in current_allocation.items():
            if k != best["pool"] and v > 0:
                moves.append({"from": k, "to": best["pool"], "amount": v})
        return moves
