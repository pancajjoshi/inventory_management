"""Auth router — Azure AD OAuth2 + JWT."""
from datetime import timedelta
from fastapi import APIRouter, HTTPException
from fastapi.responses import RedirectResponse
from app.auth import authenticate_user, create_access_token, create_refresh_token
from app.config import settings

router = APIRouter()


@router.get("/health")
async def health():
    return {"status": "ok"}


@router.get("/login")
async def login_redirect():
    if not all([settings.AZURE_AD_CLIENT_ID, settings.AZURE_AD_REDIRECT_URI, settings.AZURE_AD_TENANT_ID]):
        raise HTTPException(status_code=500, detail="Azure AD configuration missing")
    url = (f"https://login.microsoftonline.com/{settings.AZURE_AD_TENANT_ID}/oauth2/v2.0/authorize"
           f"?client_id={settings.AZURE_AD_CLIENT_ID}&response_type=code"
           f"&redirect_uri={settings.AZURE_AD_REDIRECT_URI}&scope=openid profile email&response_mode=query")
    return RedirectResponse(url)


@router.get("/callback")
async def auth_callback(code: str):
    try:
        user = await authenticate_user(code)
        return {
            "user": user,
            "access_token": create_access_token({"sub": user["id"], "role": user["role"]}),
            "refresh_token": create_refresh_token({"sub": user["id"], "role": user["role"]}),
            "token_type": "bearer",
        }
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Authentication failed: {exc}")
