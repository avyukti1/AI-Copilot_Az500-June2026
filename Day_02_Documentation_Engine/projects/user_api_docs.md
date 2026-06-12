# User Profile API

Version: `1.0`
Base URL: `https://api.contoso.example/v1`

## Endpoints

### User

#### `GET /users/{userId}`

Fetch a user profile by id.

Path parameters:

| Name | Type | Required |
|---|---|---|
| `userId` | `string` | `True` |

Responses:

| Status | Body |
|---|---|
| `200` | `User` |
| `404` | `Error` |

#### `PATCH /users/{userId}`

Update mutable profile fields.

Path parameters:

| Name | Type | Required |
|---|---|---|
| `userId` | `string` | `True` |

Request body:

| Field | Type |
|---|---|
| `displayName` | `string` |
| `timezone` | `string` |
| `phone` | `string` |

Responses:

| Status | Body |
|---|---|
| `200` | `User` |
| `400` | `Error` |

## Models

### User

| Field | Type |
|---|---|
| `userId` | `string` |
| `displayName` | `string` |
| `email` | `string` |
| `timezone` | `string` |
| `phone` | `string` |

### Error

| Field | Type |
|---|---|
| `code` | `string` |
| `message` | `string` |
