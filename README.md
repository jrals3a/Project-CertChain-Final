# CertChain – Blockchain-Verified Academic Credentials

CSC 122 final project (Django 5.2). Students register credentials; each file is
fingerprinted with SHA-256 and recorded in a hash-linked ledger (`Block`), and
anyone can verify a document or hash (`VerificationLog`).

## Features

| Area | What it does |
|---|---|
| Accounts | Sign up (with institution), log in/out, change password, reset password (email printed to the console in development) |
| Dashboard (login required) | Bootstrap cards of **your** credentials with a ledger status badge |
| Create | Upload title, type, issuer, date and a PDF/PNG/JPG. The file is hashed and a new block is appended |
| Read | Credential detail: fingerprint, block, previous/block hash, verification history |
| Update | Edit details (not the file). Edits are flagged **Changed since recorded** because the block is not rewritten |
| Delete | Confirmation page; the ledger block stays (append-only) |
| Permissions | `LoginRequiredMixin` on every dashboard view; `UserPassesTestMixin` so only the owner can see, edit or delete (others get 403) |
| Verify (public) | Upload a file or paste a hash → Valid / Not found. Every check is logged |
| Validate Chain (public) | Recomputes every block hash and link, and reports tampering |
| Admin | Customized Django admin (read-only ledger, integrity actions) |

## Setup
```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo      # sample users, credentials, blocks, verification logs
python manage.py runserver
```
Open http://127.0.0.1:8000/

Demo logins (local demo data created by `seed_demo`):

| User | Password | Role |
|---|---|---|
| `abel`, `maria`, `devon` | `student-pass-2026` | students (own credentials) |
| `admin` | `certchain-demo-2026` | superuser, http://127.0.0.1:8000/admin/ |

`seed_demo` deliberately changes one of devon's records behind the app's back, so
**Validate Chain** and the dashboard show a tampered example.

Run tests: `python manage.py test` (27 tests)

## URL map

| URL | View | Access |
|---|---|---|
| `/` | `HomePageView` (TemplateView) | public |
| `/accounts/signup/`, `login/`, `logout/` | `SignUpView`, Django auth views | public |
| `/accounts/password_change/`, `password_reset/` | Django auth views | login / public |
| `/credentials/` | `CredentialListView` | login |
| `/credentials/new/` | `CredentialCreateView` | login |
| `/credentials/<id>/` | `CredentialDetailView` | owner only |
| `/credentials/<id>/edit/` | `CredentialUpdateView` | owner only |
| `/credentials/<id>/delete/` | `CredentialDeleteView` | owner only |
| `/verify/` | `VerifyView` (FormView) | public |
| `/chain/` | `ChainView` (TemplateView) | public |
| `/admin/` | Django admin | staff |

## Project layout

- `accounts/` – `CustomUser` (adds `institution`), signup form/view
- `credentials/` – `Credential`, `Block`, `VerificationLog`; forms; CRUD, verify and chain views; `utils.py` (hashlib ledger logic); `seed_demo` command
- `templates/` – `base.html` (Bootstrap navbar, messages), `credentials/`, `registration/`, `403.html`
