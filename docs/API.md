# API quick reference

Base URL: `http://localhost:4000/api/v1`

- `POST /auth/register` `{name,email,password}`
- `POST /auth/login` `{email,password}` → bearer token
- `GET /properties?q=&city=`
- `GET /properties/:id`
- `GET /availability?roomTypeId=&checkIn=&checkOut=`
- `POST /reservations` (auth) `{roomTypeId,checkIn,checkOut,guests}`
- `POST /reservations/:id/pay` (auth) `{outcome:"success"|"fail"}` sandbox only
- `GET /reservations` (auth)
- `POST /reservations/:id/cancel` (auth)
- `GET /dashboard` (manager/support/admin)
- `GET /health`

Interactive OpenAPI: `/api-docs`. Error format: `{error, details?}`. Input is validated server-side with Zod. Pagination defaults are bounded; extend list APIs with cursor pagination before large production datasets.
