import json
import boto3
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('TodosTable')  # Matches our table name

def lambda_handler(event, context):
    http_method = event['httpMethod']
    if http_method == 'POST':
        # Create a new todo
        body = json.loads(event['body'])
        item = {
            'id': str(datetime.now().timestamp()),  # Simple unique ID
            'task': body['task']
        }
        table.put_item(Item=item)
        return {
            'statusCode': 200,
            'body': json.dumps({'message': 'Todo created', 'id': item['id']})
        }
    elif http_method == 'GET':
        # Get all todos
        response = table.scan()
        items = response['Items']
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'  # Basic CORS
            },
            'body': json.dumps(items)
        }
    else:
        return {
            'statusCode': 405,
            'body': json.dumps({'error': 'Method not allowed'})
        }