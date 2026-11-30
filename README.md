# Django Real-Time Chat

A Django backend starter for private rooms, real-time messaging and notifications. It uses Django REST Framework for the HTTP API, Django Channels for WebSockets, Redis as the channel layer and PostgreSQL for persistence.

## Features

- JWT authentication for REST endpoints
- Create rooms and join a room using its UUID invite identifier
- Room membership checks for room history and WebSocket connections
- Real-time WebSocket message broadcast
- Persistent message history
- Notification records for other room participants
- Mark notifications as read
- Django admin
- Docker Compose with PostgreSQL and Redis
- Basic API tests

## Run with Docker

```bash
cp .env.example .env
docker compose up --build
```

API: http://localhost:8000/api/  
Admin: http://localhost:8000/admin/

Create an admin account:

```bash
docker compose exec web python manage.py createsuperuser
```

## Authentication

Get JWT tokens:

```http
POST /api/auth/token/
Content-Type: application/json

{"username":"your-user","password":"your-password"}
```

Use `Authorization: Bearer <access>` for REST requests. Refresh at `POST /api/auth/token/refresh/`.

## REST endpoints

- `GET/POST /api/rooms/` — list your rooms or create a room (creator becomes first participant)
- `GET/PATCH/DELETE /api/rooms/{uuid}/` — view or manage a room you belong to
- `POST /api/rooms/{uuid}/join/` — join a room when you have its UUID
- `GET /api/messages/?room={uuid}` — fetch message history for a room you belong to
- `GET /api/notifications/` — list your notifications
- `POST /api/notifications/{id}/mark_read/` — mark a notification as read

## WebSocket

Connect to:

```
ws://localhost:8000/ws/rooms/{room_uuid}/
```

The current WebSocket route uses Django session authentication (browser session cookie) through Channels' `AuthMiddlewareStack`. Sign in through Django's session-based admin or another session-enabled frontend before connecting. REST endpoints use JWT; JWT-over-WebSocket middleware is a recommended next enhancement.

Send JSON:

```json
{"message":"Hello team!"}
```

The server broadcasts a JSON message event to connected room participants. Messages are persisted and notifications are created for the other participants.

## Run tests

```bash
python manage.py test
```

## Production notes

This is a learning/starter project. Before production, add JWT authentication middleware for WebSockets, invitation tokens with expiry and access controls, message rate limits, pagination, attachment storage/scanning, delivery/read receipts, moderation, monitoring and deployment hardening.

## License

MIT (see LICENSE).
