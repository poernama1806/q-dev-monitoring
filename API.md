# API Documentation

## Functions

### `get_identity_store_id(sso_admin_client)`

Retrieves the Identity Store ID from AWS SSO Admin service.

**Parameters:**
- `sso_admin_client` (boto3.client): SSO Admin client instance

**Returns:**
- `str`: Identity Store ID if found, None otherwise

**Example:**
```python
sso_admin_client = boto3.client('sso-admin')
identity_store_id = get_identity_store_id(sso_admin_client)
```

### `get_username_from_user_id(identity_store_client, identity_store_id, user_id)`

Retrieves username from IAM Identity Center using User ID.

**Parameters:**
- `identity_store_client` (boto3.client): Identity Store client instance
- `identity_store_id` (str): Identity Store ID
- `user_id` (str): User ID to look up

**Returns:**
- `str`: Username if found, original user_id if not found or no access

**Example:**
```python
identity_store_client = boto3.client('identitystore')
username = get_username_from_user_id(identity_store_client, identity_store_id, 'user-123')
```

### `check_aws_access()`

Validates AWS credentials and permissions before script execution.

**Returns:**
- `bool`: True if AWS access is configured, False otherwise

**Raises:**
- Prints detailed error messages and setup instructions if credentials are missing

**Example:**
```python
if not check_aws_access():
    sys.exit(1)
```

### `query_user_messages(month=None, bucket_name='q-dev-monitoring-demo', region='us-east-1', account_id='506314646276')`

Main function that queries S3 for Q Developer analytics data and aggregates user message statistics.

**Parameters:**
- `month` (int, optional): Filter data by specific month (1-12). If None, processes all available months
- `bucket_name` (str): S3 bucket containing the analytics data
- `region` (str): AWS region for S3 operations
- `account_id` (str): AWS account ID used in the S3 path structure

**Returns:**
- `dict`: Dictionary with usernames as keys and message statistics as values
  ```python
  {
      'john.doe': {'sent': 45, 'interacted': 32, 'user_id': 'user-123'},
      'jane.smith': {'sent': 23, 'interacted': 18, 'user_id': 'user-456'}
  }
  ```

**Data Processing:**
1. Lists CSV files in S3 bucket with prefix matching the account/region/month pattern
2. Downloads and parses each CSV file
3. Aggregates message counts per user across all files
4. Displays results sorted by messages sent (descending)

**Error Handling:**
- Continues processing if individual CSV files fail to download or parse
- Skips non-numeric values in message count columns
- Prints error messages for failed file operations

**Example:**
```python
# Query all months
results = query_user_messages(bucket_name='my-bucket', region='us-west-2')

# Query specific month
results = query_user_messages(month=8, bucket_name='my-bucket')
```

## Data Schema

### Input CSV Format

Expected CSV structure in S3:

| Column | Type | Description |
|--------|------|-------------|
| UserId | string | Unique identifier for the user |
| Chat_MessagesSent | integer | Number of messages sent by user |
| Chat_MessagesInteracted | integer | Number of messages user interacted with |

### S3 Path Structure

```
s3://bucket-name/metrics/AWSLogs/{account_id}/QDeveloperLogs/by_user_analytic/{region}/2025/{month:02d}/file.csv
```

**Path Components:**
- `bucket-name`: S3 bucket containing analytics data
- `account_id`: AWS account ID (e.g., 506314646276)
- `region`: AWS region (e.g., us-east-1)
- `month`: Two-digit month (01-12)

### Output Format

Console output displays user statistics in descending order by messages sent:

```
Message Count Summary by User:
----------------------------------------------------------------------
User: user-123
Messages Sent: 45
Messages Interacted: 32
----------------------------------------------------------------------
```

## Error Codes

| Exit Code | Description |
|-----------|-------------|
| 0 | Success |
| 1 | AWS credentials not configured or invalid |
| 1 | Missing required bucket name |

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| AWS_PROFILE | AWS profile name | Optional |
| AWS_ACCESS_KEY_ID | AWS access key | Optional* |
| AWS_SECRET_ACCESS_KEY | AWS secret key | Optional* |
| AWS_DEFAULT_REGION | Default AWS region | Optional |

*Required if not using AWS CLI or IAM roles
