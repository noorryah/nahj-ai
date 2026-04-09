from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Nehj AI is running 🚀"}

@app.post("/lti-launchuvicorn main:app --reload")
async def lti_launch(request: Request):
    form_data = await request.form()
    user = form_data.get("name")
    course = form_data.get("context_title")

    return {
        "message": "LTI Launch Success",
        "user": user,
        "course": course
    }