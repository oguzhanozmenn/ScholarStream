import jwt
import datetime
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

SECRET_KEY = "scholar-secret-key-2026"  # Staj mülakatında bunun 'Environment Variable' olması gerektiğini söylemelisin!
ALGORITHM = "HS256"


class User(BaseModel):
    username: str
    password: str


users_db = []


@app.post("/register")
async def register(user: User):
    users_db.append(user)
    return {"message": f"Kullanıcı {user.username} başarıyla oluşturuldu!"}


@app.post("/login")
async def login(user: User):
    for u in users_db:
        if u.username == user.username and u.password == user.password:
            # Biletin (Token) içine ne koyacağımızı belirliyoruz
            payload = {
                "sub": user.username,
                "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=24)  # 24 saat geçerli
            }
            token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
            return {"access_token": token, "token_type": "bearer"}

    raise HTTPException(status_code=401, detail="Hatalı giriş")