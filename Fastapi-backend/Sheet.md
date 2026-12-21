# FastAPI Backend — Quick Cheat Sheet

## 1. Environment & `uv` Commands
--Non UV commands
--py -3 -m venv .venv
--.\.venv\Scripts\activate
--pip install "fastapi[all]"
- Initialize project: `uv init`
- Install package (with OneDrive fix): `uv add <package-name> --link-mode=copy`
-Example- uv add "fastapi[standard]" --link-mode=copy

#-To avoid having to type --link-mode=copy every time you run uv add later in the course, you can also set the environment variable once in your PowerShell session:
- Set copy mode for current PowerShell session: `$env:UV_LINK_MODE = "copy"`
- Run dev server: `uv run uvicorn main:app --reload`
- Export `requirements.txt` (for Docker/deploy later): `uv export --format requirements-txt > requirements.txt`

## 2. OneDrive Gotcha
- `uv` uses hardlinks by default from `AppData\Local\uv\cache` into `.venv`.
- OneDrive blocks cross-folder hardlinks (`os error 396`), so use `--link-mode=copy`.
- Always keep `.venv/` in `.gitignore`.

## 3. Course Version Mismatches (2021 Course → Modern Stack)
- **Pydantic v1 → v2**
  - `.dict()` → `.model_dump()`
  - `orm_mode = True` → `from_attributes = True`
  - `BaseSettings` → moved to separate package `pydantic-settings`
- **SQLAlchemy 1.4 → 2.0**
  - Legacy `db.query(...)` vs modern `select(...)`
- **Python / Auth**
  - `datetime.utcnow()` → deprecated in newer Python; use timezone-aware `datetime.now(timezone.utc)`

## 4. Useful URLs
- Local API: `http://127.0.0.1:8000`
- Swagger UI (interactive docs): `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## 5. Scratchpad / Notes
-# Pyhton virtual envioronments
- Lets say we craeted a project-Project 1 with fastapi v1.2.1 and there is another project "project-2" which requires newer features of fastapi say fastapiv.2.4.3 now if we want to test newer version we have upgrade fastapi to newer version on our local machine which can affect the project-1 if there are conflicts. to avoid this we can create virtaul environments which will not affect other virtaul environments rather than using local machine. 
# Both of these virtual environments rae compleletely seperated and isolated from each other and we can install multiple diffrent versions of a single package.
- Activating virtaul environment=.\.venv\Scripts\Activate.ps1
- Deactivating virtual environment=deactivate
