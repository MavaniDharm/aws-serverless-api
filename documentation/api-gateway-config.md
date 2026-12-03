# API Gateway Configuration

| Setting | Value |
|---------|-------|
| API type | HTTP API |
| API name | hello-http-api |
| Region | us-east-1 (N. Virginia) |
| Route | `GET /hello` |
| Integration | Lambda function `hello-api` (same region) |
| Stage | `$default` (auto-deploy enabled) |
| Authorization | None |

## Invoke URL format
```
https://<api-id>.execute-api.us-east-1.amazonaws.com/hello
```

## Expected response
```json
{"message": "Hello from AWS Lambda!", "author": "Dharm Mavani", "project": "Serverless API"}
```

## Test from the command line (optional)
```bash
curl https://<api-id>.execute-api.us-east-1.amazonaws.com/hello
```
