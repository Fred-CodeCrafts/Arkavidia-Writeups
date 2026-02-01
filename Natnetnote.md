# Natnetnote

## Architecture

The challenge is a Next.js frontend, Go/Gin backend, and Playwright bot.

The backend verifies a JWT cookie named `token` using a key read from `JWT_SECRET`.

## User-token to JWT escalation

Registration stores a `user_token` for each account:

```go
timestamp := time.Now().UnixMilli()
dataWithTimestamp := fmt.Sprintf("%s:%d", data, timestamp)
hash := sha256.Sum256([]byte(dataWithTimestamp))
return hex.EncodeToString(hash[:])
```

The report endpoint accepts a `token` field and looks up a matching `user_token`:

```go
var utoken string
var id int
var username, role string
err := h.db.QueryRow(
    `SELECT id, username, role FROM users WHERE user_token = ?`,
    req.Token,
).Scan(&id, &username, &role)
```

If the row is not an admin, it creates a report log and stops. If the supplied token belongs to an admin, the backend generates an admin JWT.

## Bot report chain

The bot loads the resulting JWT into a browser cookie and visits the submitted URL. The report route is the path that introduces the bot and its stronger privileges.

The likely final step is to make the bot request a URL that triggers access to draft announcements or another admin-only endpoint, then query `/flag?q=...` to confirm flag substrings.

## Source evidence

The Docker compose declares the test environment value:

```text
JWT_SECRET=REDACTED_JGNLUPADIGANTIPLS
FLAG=ARKAV{testing_jgnlupadigantipls}
```

This is explicitly a development/testing flag and should not be presented as the live Arkavidia key.
