# AccsesGuard
Still under active development README will be written soon!

## Login setup
Copy `backend/.env.example` to `backend/.env`, set `MONGODB_URI`, and set
`JWT_SECRET_KEY` to a securely generated random value. Accounts are provisioned
outside the application in the MongoDB `AcCsesGuard.users` collection with a
lowercase `email` and a bcrypt `password_hash`; registration is not exposed.

Generate a password hash with:

```sh
cd backend
.venv/bin/python -c 'import bcrypt, getpass; print(bcrypt.hashpw(getpass.getpass().encode(), bcrypt.gensalt()).decode())'
```

The login API returns a one-hour JWT. Send it as a bearer token when checking
the current account with `GET /api/auth/me`.

## AI Declaration
Look at the AiDeclaration.md . There the AI ussage is documented