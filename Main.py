from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class TradingSignal(BaseModel):
    agent_id: str
    symbol: str
    action: str
    entry_price: float
    take_profit: float
    stop_loss: float

@app.post("/filter-signal")
async def filter_signal(signal: TradingSignal):
    risk = signal.entry_price - signal.stop_loss
    reward = signal.take_profit - signal.entry_price
    if risk > 0 and reward / risk >= 3:
        return {"status": "accepted", "signal": signal}
    else:
        raise HTTPException(status_code=400, detail="Risk-reward ratio does not meet 1:3 requirement")
