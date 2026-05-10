"""JWT helpers and Azure AD OAuth."""
from datetime import datetime, timedelta
from typing import Optional
import httpx, jwt
from app.config import settings


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    p = data.copy()
    p["exp"] = datetime.utcnow() + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    return jwt.encode(p, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)


def create_refresh_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    p = data.copy()
    p["exp"] = datetime.utcnow() + (expires_delta or timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS))
    return jwt.encode(p, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)


def decode_jwt(token: str) -> dict:
    try:
        return jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise ValueError("Token has expired")
    except jwt.InvalidTokenError:
        raise ValueError("Invalid token")


async def authenticate_user(auth_code: str) -> dict:
    url = f"https://login.microsoftonline.com/{settings.AZURE_AD_TENANT_ID}/oauth2/v2.0/token"
    data = {"grant_type": "authorization_code", "client_id": settings.AZURE_AD_CLIENT_ID, "client_secret": settings.AZURE_AD_CLIENT_SECRET, "code": auth_code, "redirect_uri": settings.AZURE_AD_REDIRECT_URI}
    async with httpx.AsyncClient() as c:
        r = await c.post(url, data=data)
    if r.status_code != 200:
        raise ValueError("Azure AD authentication failed")
    token = r.json().get("access_token")
    async with httpx.AsyncClient() as c:
        ur = await c.get("https://graph.microsoft.com/oidc/userinfo", headers={"Authorization": f"Bearer {token}"})
    if ur.status_code != 200:
        raise ValueError("Failed to get user info from Microsoft Graph")
    info = ur.json()
    return {"id": info.get("sub"), "email": info.get("email"), "name": info.get("name"), "role": "STORE_MANAGER"}


def get_current_user(token: str) -> dict:
    p = decode_jwt(token)
    if not p.get("sub"):
        raise ValueError("Invalid token: missing user ID")
    return {"id": p["sub"], "email": p.get("email", ""), "name": p.get("name", ""), "role": "STORE_MANAGER"}
