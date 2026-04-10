from fastapi import FastAPI, UploadFile, File, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import tensorflow as tf
import numpy as np
from PIL import Image

app = FastAPI(title="Real vs Fake Image Detection API")

templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")

try:
    model = tf.keras.models.load_model("model.h5")
    print("Model loaded successfully")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None


def preprocess_image(image: Image.Image):
    image = image.convert("RGB")
    image = image.resize((256, 256))

    img_array = np.array(image).astype("float32")
    img_array = np.expand_dims(img_array, axis=0)

    return img_array


def predict_label(img_array):

    prediction = model.predict(img_array)

    score = float(prediction[0][0])

    print("Prediction score:", score)

    if score >= 0.5:
        return "Real"
    else:
        return "Fake"



@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        name="index.html",
        request=request,
        context={"request": request, "result": None}
    )


@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")

    try:
        image = Image.open(file.file)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image")

    processed = preprocess_image(image)

    result = predict_label(processed)

    return {"prediction": result}


@app.post("/predict-ui", response_class=HTMLResponse)
async def predict_ui(request: Request, file: UploadFile = File(...)):

    if model is None:
        return templates.TemplateResponse(
            name="index.html",
            request=request,
            context={"request": request, "result": "Model not loaded"}
        )

    try:
        image = Image.open(file.file)

        processed = preprocess_image(image)

        result = predict_label(processed)

    except Exception:
        result = "Invalid image"

    return templates.TemplateResponse(
        name="index.html",
        request=request,
        context={"request": request, "result": result}
    )
