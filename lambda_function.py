import json
import random
import string
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('url-table')

def lambda_handler(event, context):

    long_url = event['queryStringParameters']['url']

    short_id = ''.join(random.choices(string.ascii_letters + string.digits, k=6))

    table.put_item(
        Item={
            'shortId': short_id,
            'url': long_url
        }
    )

    return {
        'statusCode': 200,
        'body': json.dumps({
            "shortId": short_id
        })
    }