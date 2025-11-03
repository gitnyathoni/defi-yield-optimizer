from src.rebalancer import Rebalancer
def test_rebalance():
    pools = [{"pool":"aave","apy":5.0},{"pool":"compound","apy":8.0}]
    r = Rebalancer(pools)
    moves = r.rebalance({"aave":100,"compound":0})
    assert any(m["to"]=="compound" for m in moves)
