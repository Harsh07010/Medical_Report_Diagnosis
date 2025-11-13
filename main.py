from fastapi import FastAPI

app=FastAPI()

@app.get("/health")
def healthcheck():
    return {"message":"ok"}

def main():
    print("hello from medical report diagnosis")

if __name__=="__main__":
    main()