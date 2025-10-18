output "api_endpoint" {
  value = aws_apigatewayv2_api.todo_api.api_endpoint
}

output "dynamodb_table_name" {
  value = aws_dynamodb_table.todos.name
}