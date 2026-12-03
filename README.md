<div align="center">

# ⚡ Serverless API (AWS Lambda)

**Building a serverless REST API with AWS Lambda and Amazon API Gateway**

![AWS](https://img.shields.io/badge/AWS-Lambda-orange?logo=awslambda&logoColor=white)
![API Gateway](https://img.shields.io/badge/Amazon-API%20Gateway-purple?logo=amazonapigateway&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Region](https://img.shields.io/badge/Region-us--east--1%20(N.%20Virginia)-blue)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

</div>

---

## 👤 Intern Details

| Field | Details |
|-------|---------|
| **Intern ID** | CIS259 |
| **Full Name** | Dharm Mavani |
| **No. of Weeks** | 2 |
| **Project Name** | Serverless API (AWS Lambda) |
| **Project Scope** | Build a serverless REST API using AWS Lambda and Amazon API Gateway (HTTP API) in the US East (N. Virginia) region that returns a JSON response on `GET /hello`, without managing any servers. |
| **Internship** | Cloud Computing Internship, CodTech IT Solutions |

---

## 📌 Table of Contents
1. [Project Overview](#-project-overview)
2. [Objectives](#-objectives)
3. [Architecture](#-architecture)
4. [Technologies Used](#-technologies-used)
5. [Project Structure](#-project-structure)
6. [Source Code](#-source-code)
7. [Step-by-Step Implementation](#-step-by-step-implementation)
8. [Screenshots](#-screenshots)
9. [Testing and Verification](#-testing-and-verification)
10. [Troubleshooting](#-troubleshooting)
11. [Security Considerations](#-security-considerations)
12. [Cleanup](#-cleanup)
13. [Key Learnings](#-key-learnings)
14. [Conclusion](#-conclusion)

---

## 📖 Project Overview
This project builds a **serverless API**. The business logic is a small **AWS Lambda** function written in Python, and **Amazon API Gateway** exposes it through a public HTTPS URL. When a user opens `/hello`, API Gateway triggers the Lambda function, which returns a JSON message. There is no server to set up, patch, or scale, and AWS charges only for actual requests.

## 🎯 Objectives
- Create a Lambda function in Python.
- Test the function inside the Lambda console.
- Create an HTTP API in API Gateway with a `GET /hello` route.
- Connect the route to the Lambda function.
- Call the API from a browser and verify the JSON response.

## 🏗️ Architecture

```
   User (Browser / Postman)
        │  GET /hello  (HTTPS)
        ▼
 Amazon API Gateway (HTTP API)
 route: GET /hello   stage: $default
        │  triggers
        ▼
 AWS Lambda function: hello-api  (Python 3.12)
        │  returns
        ▼
 JSON response  { "message": "Hello from AWS Lambda!", ... }
```

## 🛠️ Technologies Used
- **AWS Lambda** (serverless compute)
- **Amazon API Gateway** (HTTP API)
- **Amazon CloudWatch Logs** (automatic logging)
- **Python 3.12**
- **JSON**

## 📂 Project Structure

```
aws-serverless-api/
├── README.md
├── source-code/
│   └── lambda_function.py
├── screenshots/
│   ├── 01-lambda-code.png
│   ├── 02-lambda-test-success.png
│   ├── 03-api-gateway-routes.png
│   └── 04-api-live-response.png
└── documentation/
    ├── test-event.json
    └── api-gateway-config.md
```

## 💻 Source Code

### `source-code/lambda_function.py`
```python
import json


def lambda_handler(event, context):
    # This function runs every time the API is called.
    # It builds a simple JSON message and returns it to the caller.
    response = {
        "message": "Hello from AWS Lambda!",
        "author": "Dharm Mavani",
        "project": "Serverless API"
    }

    # API Gateway expects statusCode, headers and a string body.
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(response)
    }
```

### `documentation/test-event.json`
```json
{
  "key1": "value1",
  "key2": "value2"
}
```

---

## 🚀 Step-by-Step Implementation

> **Important:** Create the Lambda function and the API in the **same region** (US East N. Virginia `us-east-1`). API Gateway cannot connect to a Lambda function in a different region.

### Step 1: Create the Lambda function
1. Sign in to the AWS Console and select the region **US East (N. Virginia)**.
2. Open **Lambda** → **Create function** → **Author from scratch**.
3. **Function name:** `hello-api`
4. **Runtime:** Python 3.12
5. Click **Create function**.

### Step 2: Write and deploy the code
1. In the **Code** tab, open `lambda_function.py`.
2. Replace the default code with the code shown in [Source Code](#-source-code).
3. Click **Deploy** and wait for "Successfully updated the function".

📸 *Screenshot: `01-lambda-code.png`*

### Step 3: Test the function
1. Open the **Test** tab and create a new event (any name, default template).
2. Click **Test**.
3. The result shows **Executing function: succeeded** with `statusCode: 200`.

📸 *Screenshot: `02-lambda-test-success.png`*

### Step 4: Create the HTTP API
1. Open **API Gateway** → **Create API** → **HTTP API** → **Build**.
2. **API name:** `hello-http-api` and complete the wizard (a route can be added afterwards).
3. Keep the stage `$default` with auto-deploy enabled.

### Step 5: Create the route and attach the Lambda integration
1. In the left menu click **Routes** → **Create**.
2. Method **GET**, path `/hello` → **Create**.
3. Select the route → **Attach integration** → **Create and attach an integration**.
4. Integration type **Lambda function**, region `us-east-1`, function `hello-api` → **Create**.
5. Click **Deploy** (stage `$default`).

📸 *Screenshot: `03-api-gateway-routes.png`*

### Step 6: Call the API
1. Open **Stages** → `$default` and copy the **Invoke URL**.
2. Add `/hello` at the end and open it in the browser:
   `https://<api-id>.execute-api.us-east-1.amazonaws.com/hello`
3. The browser shows the JSON response.

📸 *Screenshot: `04-api-live-response.png`*

---

## 🖼️ Screenshots

### 1. Lambda function and code
![Lambda code](screenshots/01-lambda-code.png)

### 2. Lambda test succeeded
![Lambda test success](screenshots/02-lambda-test-success.png)

### 3. API Gateway route and integration
![API Gateway routes](screenshots/03-api-gateway-routes.png)

### 4. Live API response in the browser
![API live response](screenshots/04-api-live-response.png)

---

## ✅ Testing and Verification

| Test | Expected Result | Status |
|------|-----------------|--------|
| Lambda console test | `statusCode: 200`, execution succeeded | ✅ Passed |
| Open `GET /hello` in browser | JSON message returned | ✅ Passed |
| Response content type | `application/json` | ✅ Passed |

**Expected output:**
```json
{"message": "Hello from AWS Lambda!", "author": "Dharm Mavani", "project": "Serverless API"}
```

## 🧰 Troubleshooting

| Problem | Cause | Fix |
|---------|-------|-----|
| `{"message":"Not Found"}` | URL missing `/hello`, or route not created/deployed | Use the full URL ending in `/hello`, confirm route `GET /hello` exists, click Deploy |
| `{"message":"Forbidden"}` | Authorization set on the route, or wrong stage in URL | Set Authorization to None and use the correct Invoke URL |
| Lambda not listed when attaching integration | Lambda is in a different region | Create the Lambda in the same region as the API (us-east-1) |
| `{"message":"Internal Server Error"}` | Code error or wrong response format | Check the Lambda test result and CloudWatch logs; return `statusCode` and a string `body` |
| Code changes not visible | Function was not deployed | Click **Deploy** after editing the code |

## 🔒 Security Considerations
- This demo API is public and returns only a static message, with no sensitive data.
- For real projects add authorization (IAM, JWT, or API keys), throttling, and input validation.
- Lambda runs with a least-privilege execution role created by AWS.
- Account ID and personal identifiers were hidden (blurred) in the screenshots.

## 🧹 Cleanup
To avoid unwanted charges:
1. API Gateway → select `hello-http-api` → **Actions → Delete**.
2. Lambda → select `hello-api` → **Actions → Delete**.
3. CloudWatch → **Log groups** → delete `/aws/lambda/hello-api` (optional).

## 📚 Key Learnings
- How serverless architecture works and why no servers are needed.
- Creating and testing an AWS Lambda function in Python.
- Exposing a Lambda function as an HTTP endpoint with API Gateway.
- Why Lambda and API Gateway must be in the same region.
- Debugging API errors such as Not Found and Forbidden.

## 🏁 Conclusion
A serverless API was built using AWS Lambda and Amazon API Gateway. The `GET /hello` endpoint returns a JSON response, scales automatically, and needs no server management. This project gave hands-on practice with serverless design on AWS.

---

<div align="center">

**Made by Dharm Mavani** | Intern ID: CIS259 | CodTech IT Solutions

</div>
