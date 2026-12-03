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
