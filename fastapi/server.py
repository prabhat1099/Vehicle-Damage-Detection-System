from fastapi import FastAPI , File, UploadFile
from model_helper import predict


app = FastAPI()

@app.get("/")
def home():
    return "welcome to vehicle damage detction"

@app.post("/predict")
async def get_prediction(file :UploadFile = File(...)):
    try:
        image_bytes = await file.read()
        image_path = "temp_file.jpg"
        with open(image_path, "wb") as f:
            f.write(image_bytes)
        
        prediction = predict(image_path)
        return prediction

    except Exception as e:
        return {"error message ": str(e)}    