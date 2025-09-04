#!/usr/bin/env python3
"""
Q Developer User Analytics Query Script

Prerequisites:
1. AWS access configured (CLI, profile, or environment variables)
2. Python 3.x with boto3 library: pip install boto3
3. IAM permissions: s3:GetObject, s3:ListBucket, identitystore:DescribeUser, identitystore:ListUsers
4. Access to Q Developer analytics S3 bucket
5. Access to IAM Identity Center (SSO) instance

Usage:
    python3 query_user_messages.py [month] [bucket_name] [region] [profile]
    
Examples:
    python3 query_user_messages.py                                    # All months, default settings
    python3 query_user_messages.py 8                                  # August only
    python3 query_user_messages.py 8 my-bucket us-west-2 MyProfile   # Custom settings
"""

import boto3
import csv
from io import StringIO
import sys

def get_identity_store_id(sso_admin_client):
    """Get the Identity Store ID from SSO Admin"""
    try:
        response = sso_admin_client.list_instances()
        if response['Instances']:
            return response['Instances'][0]['IdentityStoreId']
    except Exception as e:
        print(f"Warning: Could not get Identity Store ID: {e}")
    return None

def get_username_from_user_id(identity_store_client, identity_store_id, user_id):
    """Get username from IAM Identity Center using User ID"""
    try:
        response = identity_store_client.describe_user(
            IdentityStoreId=identity_store_id,
            UserId=user_id
        )
        return response.get('UserName', user_id)
    except Exception:
        # If user not found or no access, return the original user_id
        return user_id

def query_user_messages(month=None, bucket_name='q-dev-monitoring-demo', region='us-east-1', account_id='506314646276'):
    session = boto3.Session(region_name=region)
    s3 = session.client('s3')
    
    # Initialize Identity Center clients
    sso_admin_client = session.client('sso-admin', region_name=region)
    identity_store_client = session.client('identitystore', region_name=region)
    
    # Get Identity Store ID
    identity_store_id = get_identity_store_id(sso_admin_client)
    if not identity_store_id:
        print("Warning: Could not retrieve Identity Store ID. Will display User IDs instead of usernames.")
    
    # List CSV files for specific month or all
    prefix = f'metrics/AWSLogs/{account_id}/QDeveloperLogs/by_user_analytic/'
    if month:
        prefix += f'{region}/2025/{month:02d}/'
    
    response = s3.list_objects_v2(Bucket=bucket_name, Prefix=prefix)
    
    user_totals = {}
    
    for obj in response.get('Contents', []):
        if obj['Key'].endswith('.csv'):
            try:
                # Download CSV content
                csv_obj = s3.get_object(Bucket=bucket_name, Key=obj['Key'])
                csv_content = csv_obj['Body'].read().decode('utf-8')
                
                # Parse CSV
                reader = csv.DictReader(StringIO(csv_content))
                
                for row in reader:
                    user_id = row.get('UserId', '').strip('"')
                    messages_sent = row.get('Chat_MessagesSent', '0')
                    messages_interacted = row.get('Chat_MessagesInteracted', '0')
                    
                    if user_id:
                        # Get username from Identity Center
                        if identity_store_id:
                            username = get_username_from_user_id(identity_store_client, identity_store_id, user_id)
                        else:
                            username = user_id
                        
                        if username not in user_totals:
                            user_totals[username] = {'sent': 0, 'interacted': 0, 'user_id': user_id}
                        
                        if messages_sent and messages_sent.isdigit():
                            user_totals[username]['sent'] += int(messages_sent)
                        
                        if messages_interacted and messages_interacted.isdigit():
                            user_totals[username]['interacted'] += int(messages_interacted)
                            
            except Exception as e:
                print(f"Error processing {obj['Key']}: {e}")
    
    # Display results
    print("Message Count Summary by User:")
    print("-" * 70)
    for username, totals in sorted(user_totals.items(), key=lambda x: x[1]['sent'], reverse=True):
        print(f"User: {username}")
        if username != totals['user_id']:
            print(f"User ID: {totals['user_id']}")
        print(f"Messages Sent: {totals['sent']}")
        print(f"Messages Interacted: {totals['interacted']}")
        print("-" * 70)
    
    return user_totals

def check_aws_access():
    """Verify AWS access before proceeding"""
    try:
        session = boto3.Session()
        sts = session.client('sts')
        identity = sts.get_caller_identity()
        print(f"✓ AWS Access verified - Account: {identity['Account']}, User: {identity['Arn'].split('/')[-1]}")
        return True
    except Exception as e:
        print(f"✗ AWS Access failed: {str(e)}")
        print("\nTo run this script, you need AWS access. Please do ONE of the following:")
        print("\n1. Configure AWS CLI:")
        print("   aws configure")
        print("   (Enter your Access Key ID, Secret Access Key, Region, and Output format)")
        print("\n2. Set AWS Profile:")
        print("   export AWS_PROFILE=your-profile-name")
        print("\n3. Set Environment Variables:")
        print("   export AWS_ACCESS_KEY_ID=your-access-key")
        print("   export AWS_SECRET_ACCESS_KEY=your-secret-key")
        print("   export AWS_DEFAULT_REGION=your-region")
        print("\n4. Use AWS SSO:")
        print("   aws sso login --profile your-sso-profile")
        print("\nRequired IAM Permissions:")
        print("   - s3:GetObject")
        print("   - s3:ListBucket")
        print("   - identitystore:DescribeUser")
        print("   - identitystore:ListUsers")
        print("   - sso:ListInstances")
        print("\nFor more help: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-quickstart.html")
        return False

if __name__ == "__main__":
    print("Q Developer Analytics Query")
    print("=" * 30)
    
    # Check AWS access first
    if not check_aws_access():
        sys.exit(1)
    
    print()
    # Get required inputs
    bucket_name = input("Enter S3 bucket name: ").strip()
    if not bucket_name:
        print("Error: Bucket name is required")
        sys.exit(1)
    
    region = input("Enter AWS region (default: us-east-1): ").strip() or 'us-east-1'
    
    month_input = input("Enter month (1-12) or press Enter for all months: ").strip()
    month = int(month_input) if month_input.isdigit() else None
    
    print("\nConfiguration:")
    print(f"  Bucket: {bucket_name}")
    print(f"  Region: {region}")
    if month:
        print(f"  Month: {month:02d}/2025")
    else:
        print(f"  Month: All available data")
    print("-" * 50)
    
    query_user_messages(month, bucket_name, region)