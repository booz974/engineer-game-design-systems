"""Construct an allocation game and exhaustively check all fixed three-turn plans."""
import itertools
import json
from explore import explore
from replay import initial, step


def build():
    model = {"start":"day1","scenes":["day1","day2","day3","served","north_gap","south_gap"],
             "goals":["served"],"losses":["north_gap","south_gap"],
             "resources":{"north":[0,0,1],"south":[0,0,1]},"actions":[]}
    stocks = {(0,0)}
    for day,(n,s) in enumerate([(2,1),(2,3),(1,3)],1):
        next_stocks = set()
        for a,b in sorted(stocks):
            for letter,(x,y) in zip("ABC",[(3,1),(2,2),(1,3)]):
                r,t = a+x-n,b+y-s
                guard = {"north":a,"south":b}
                action = {"from":f"day{day}","id":f"{day}-{a}{b}-{letter}",
                          "min":guard,"max":guard}
                if min(r,t) < 0:
                    action["to"] = "north_gap" if r < 0 else "south_gap"
                else:
                    next_stocks.add((r,t))
                    action.update(to="served" if day == 3 else f"day{day+1}",
                                  delta={"north":x-n,"south":y-s})
                model["actions"].append(action)
        stocks = next_stocks
    return model


def evaluate():
    model = build()
    winners = []
    for plan in itertools.product("ABC",repeat=3):
        state = initial(model)
        for i,k in enumerate(plan):
            v = state["values"]
            action = f"{i+1}-{v['north']}{v['south']}-{k}"
            state = step(model,state,{"token":str(i),"revision":i,"action":action})
            if state["scene"] in model["losses"]:
                break
        if state["scene"] in model["goals"]:
            winners.append("".join(plan))
    return {"model_check":explore(model),"plans":27,"winning_plans":winners}


if __name__ == "__main__":
    print(json.dumps(evaluate(),indent=2))
