from fastapi import FastAPI,Body,UploadFile,File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from services.upload import save_file
from services.pdf import parse_pdf
from services.llm import llm
import os

app=FastAPI()

class userData(BaseModel):
    name:Optional[str]
    age:Optional[str]
    gender:Optional[str]=None
    

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message":"Hello World"}

@app.post("/master")
async def post_master(body =Body(None)):
    print(body)
    return {"message":"Successfull"}


@app.post("/uploadfile")
async def create_upload_file(file: UploadFile = File(...)):
    results = await save_file(file)
    text= parse_pdf(results["file_path"])
    json_data=await llm(text)
    os.remove(results["file_path"])
    print(json_data)
    print(file.filename)
    return json_data
if __name__=="__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", "8000")),
    )
