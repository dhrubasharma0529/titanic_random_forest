from fastapi import FastAPI
from fastapi import Request
from pipeline.prediction_pipeline import predict_surival

app = FastAPI()

@app.get('/')
async def get_root():
    return {"result":"helloworld"}
@app.post("/predict")
async def predict(request:Request):
    data = await request.json()
    input_data = data.get("input_data")
    z = predict_surival(input_data)
    return z
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app,host="127.0.0.1",port=8000)