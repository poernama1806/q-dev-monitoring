# Installation Guide

## System Requirements

- Python 3.6 or higher
- Internet connection for package installation
- AWS account with appropriate permissions

## Step-by-Step Installation

### 1. Clone or Download the Script

```bash
# If using git
git clone <repository-url>
cd q-dashboard

# Or download the script directly
wget <script-url>/query_user_messages.py
```

### 2. Set Up Python Environment

#### Option A: Virtual Environment (Recommended)
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install boto3
```

#### Option B: System-wide Installation
```bash
# Install boto3 globally
pip3 install boto3
```

### 3. Configure AWS Credentials

Choose one of the following methods:

#### Method 1: AWS CLI Configuration
```bash
# Install AWS CLI if not already installed
pip install awscli

# Configure credentials
aws configure
```

When prompted, enter:
- AWS Access Key ID
- AWS Secret Access Key
- Default region name (e.g., us-east-1)
- Default output format (json)

#### Method 2: Environment Variables
```bash
export AWS_ACCESS_KEY_ID=your-access-key-id
export AWS_SECRET_ACCESS_KEY=your-secret-access-key
export AWS_DEFAULT_REGION=us-east-1
```

#### Method 3: AWS Profile
```bash
# Set up named profile in ~/.aws/credentials
[your-profile-name]
aws_access_key_id = your-access-key-id
aws_secret_access_key = your-secret-access-key
region = us-east-1

# Use the profile
export AWS_PROFILE=your-profile-name
```

#### Method 4: AWS SSO
```bash
# Configure SSO profile
aws configure sso

# Login when needed
aws sso login --profile your-sso-profile
export AWS_PROFILE=your-sso-profile
```

### 4. Verify Installation

```bash
# Test AWS access
python3 -c "import boto3; print('boto3 version:', boto3.__version__)"

# Test script
python3 query_user_messages.py
```

## IAM Permissions Setup

### Required Permissions

Create an IAM policy with the following permissions:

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

### Attach Policy to User/Role

#### For IAM User:
1. Go to IAM Console → Users
2. Select your user
3. Click "Add permissions" → "Attach existing policies directly"
4. Create and attach the policy above

#### For IAM Role (EC2/Lambda):
1. Go to IAM Console → Roles
2. Select your role
3. Click "Attach policies"
4. Create and attach the policy above

## Troubleshooting Installation

### Common Issues

#### 1. Python Not Found
```bash
# Check Python installation
python3 --version

# Install Python if missing (Ubuntu/Debian)
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

#### 2. Permission Denied (pip)
```bash
# Use virtual environment instead of system-wide installation
python3 -m venv venv
source venv/bin/activate
pip install boto3
```

#### 3. AWS CLI Not Found
```bash
# Install AWS CLI
pip install awscli
# or
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
```

#### 4. Boto3 Import Error
```bash
# Ensure you're in the correct environment
source venv/bin/activate
pip install --upgrade boto3
```

#### 5. AWS Credentials Error
```bash
# Verify credentials are configured
aws sts get-caller-identity

# If using profile
aws sts get-caller-identity --profile your-profile-name
```

### Verification Commands

```bash
# Check Python and pip
python3 --version
pip3 --version

# Check boto3 installation
python3 -c "import boto3; print('Success')"

# Check AWS credentials
aws sts get-caller-identity

# Test S3 access (replace with your bucket)
aws s3 ls s3://your-bucket-name/
```

## Platform-Specific Notes

### Linux/Ubuntu
```bash
# Install system dependencies
sudo apt update
sudo apt install python3 python3-pip python3-venv

# Some systems may need
sudo apt install python3-dev
```

### macOS
```bash
# Install Python via Homebrew
brew install python3

# Or use system Python
python3 -m pip install --user boto3
```

### Windows
```powershell
# Install Python from python.org
# Then use Command Prompt or PowerShell
python -m venv venv
venv\Scripts\activate
pip install boto3
```

## Next Steps

After successful installation:

1. Run the script: `python3 query_user_messages.py`
2. Follow the interactive prompts
3. Review the output and verify data accuracy
4. Set up automated runs if needed (see README.md)
