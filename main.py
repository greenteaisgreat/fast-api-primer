from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/test/{foo}")
async def test(foo):
  return {"foo-who?": foo}