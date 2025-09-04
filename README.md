# Q Developer User Analytics Query Script

A Python script to analyze Q Developer user message analytics from AWS S3 storage.

## Overview

This script queries Q Developer analytics data stored in S3 and provides aggregated message statistics by user, including messages sent and messages interacted with.

## Prerequisites

- Python 3.x
- AWS CLI configured or AWS credentials available
- Required Python packages: `boto3`
- IAM permissions: `s3:GetObject`, `s3:ListBucket`, `identitystore:DescribeUser`, `identitystore:ListUsers`, `sso:ListInstances`
- Access to IAM Identity Center (SSO) instance

## Installation

1. Install dependencies:
```bash
python3 -m venv venv
source venv/bin/activate
pip install boto3
```

2. Configure AWS credentials (choose one):
```bash
# Option 1: AWS CLI
aws configure

# Option 2: Environment variables
export AWS_ACCESS_KEY_ID=your-access-key
export AWS_SECRET_ACCESS_KEY=your-secret-key
export AWS_DEFAULT_REGION=your-region

# Option 3: AWS Profile
export AWS_PROFILE=your-profile-name

# Option 4: AWS SSO
aws sso login --profile your-sso-profile
```

## Usage

### Interactive Mode
```bash
python3 query_user_messages.py
```

The script will prompt for:
- S3 bucket name
- AWS region (default: us-east-1)
- Month filter (optional, 1-12 or blank for all months)

### Command Line Arguments
```bash
python3 query_user_messages.py [month] [bucket_name] [region] [profile]
```

### Examples

```bash
# All months with default settings
python3 query_user_messages.py

# August data only
python3 query_user_messages.py 8

# Custom bucket and region
python3 query_user_messages.py 8 my-bucket us-west-2 MyProfile
```

## Output

The script displays:
- Username (from IAM Identity Center)
- User ID (if different from username)
- Total messages sent
- Total messages interacted with
- Results sorted by messages sent (descending)

Example output:
```
Message Count Summary by User:
----------------------------------------------------------------------
User: john.doe
User ID: user-123
Messages Sent: 45
Messages Interacted: 32
----------------------------------------------------------------------
User: jane.smith
User ID: user-456
Messages Sent: 23
Messages Interacted: 18
----------------------------------------------------------------------
```

## Data Structure

The script expects CSV files in S3 with the following structure:
- Path: `metrics/AWSLogs/{account_id}/QDeveloperLogs/by_user_analytic/{region}/2025/{month}/`
- CSV columns: `UserId`, `Chat_MessagesSent`, `Chat_MessagesInteracted`

## Error Handling

- **AWS Access**: Script validates credentials before execution
- **Missing Files**: Continues processing if individual CSV files fail
- **Invalid Data**: Skips non-numeric values in message counts
- **Empty Results**: Displays message if no data found

## IAM Permissions

Required IAM policy:
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:GetObject",
                "s3:ListBucket"
            ],
            "Resource": [
                "arn:aws:s3:::your-bucket-name",
                "arn:aws:s3:::your-bucket-name/*"
            ]
        },
        {
            "Effect": "Allow",
            "Action": [
                "identitystore:DescribeUser",
                "identitystore:ListUsers",
                "sso:ListInstances"
            ],
            "Resource": "*"
        }
    ]
}
```

## Troubleshooting

### Common Issues

1. **No AWS credentials**: Configure using one of the methods above
2. **Access denied**: Verify IAM permissions for the S3 bucket
3. **No data found**: Check bucket name, region, and file paths
4. **Import errors**: Ensure boto3 is installed in your environment

### Debug Mode

Add debug output by modifying the script:
```python
print(f"Processing file: {obj['Key']}")
```

## Disclaimer

⚠️ **Important**: This tool is provided "AS IS" for educational and analytical purposes. Users are solely responsible for AWS costs, data security, compliance, and proper usage. See [DISCLAIMER.md](DISCLAIMER.md) for full terms.

## Script Structure

- `check_aws_access()`: Validates AWS credentials
- `query_user_messages()`: Main processing function
- Interactive input handling
- CSV parsing and data aggregation
- Results display and formatting
