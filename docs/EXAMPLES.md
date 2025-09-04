# Usage Examples

## Basic Usage

### Interactive Mode

```bash
$ python3 query_user_messages.py
Q Developer Analytics Query
==============================
✓ AWS Access verified - Account: 506314646276, User: user-01

Enter S3 bucket name: q-dev-monitoring-demo
Enter AWS region (default: us-east-1): us-east-1
Enter month (1-12) or press Enter for all months: 

Configuration:
  Bucket: q-dev-monitoring-demo
  Region: us-east-1
  Month: All available data
--------------------------------------------------
Message Count Summary by User:
----------------------------------------------------------------------
User: user-abc123
Messages Sent: 156
Messages Interacted: 89
----------------------------------------------------------------------
User: user-def456
Messages Sent: 78
Messages Interacted: 45
----------------------------------------------------------------------
```

### Specific Month Query

```bash
$ python3 query_user_messages.py
Q Developer Analytics Query
==============================
✓ AWS Access verified - Account: 506314646276, User: user-01

Enter S3 bucket name: q-dev-monitoring-demo
Enter AWS region (default: us-east-1): 
Enter month (1-12) or press Enter for all months: 8

Configuration:
  Bucket: q-dev-monitoring-demo
  Region: us-east-1
  Month: 08/2025
--------------------------------------------------
Message Count Summary by User:
----------------------------------------------------------------------
User: user-abc123
Messages Sent: 45
Messages Interacted: 28
----------------------------------------------------------------------
```

## Command Line Usage

### All Months
```bash
python3 query_user_messages.py
```

### Specific Month
```bash
# Query August data
python3 query_user_messages.py 8

# Query December data  
python3 query_user_messages.py 12
```

### Custom Bucket and Region
```bash
python3 query_user_messages.py 8 my-analytics-bucket us-west-2
```

### Using Different AWS Profile
```bash
export AWS_PROFILE=production
python3 query_user_messages.py 8 prod-bucket us-east-1
```

## Automation Examples

### Bash Script for Monthly Reports

```bash
#!/bin/bash
# monthly_report.sh

BUCKET="q-dev-monitoring-demo"
REGION="us-east-1"
MONTH=$(date +%m)

echo "Generating Q Developer Analytics Report for Month: $MONTH"
echo "=================================================="

cd /path/to/q-dashboard
source venv/bin/activate

python3 query_user_messages.py $MONTH $BUCKET $REGION > "report_$(date +%Y%m).txt"

echo "Report saved to: report_$(date +%Y%m).txt"
```

### Cron Job Setup

```bash
# Edit crontab
crontab -e

# Add monthly report generation (1st day of each month at 9 AM)
0 9 1 * * /path/to/monthly_report.sh

# Add weekly report for current month (every Monday at 8 AM)
0 8 * * 1 cd /path/to/q-dashboard && source venv/bin/activate && python3 query_user_messages.py $(date +%m) q-dev-monitoring-demo us-east-1
```

### Python Wrapper Script

```python
#!/usr/bin/env python3
"""
Automated Q Developer Analytics Runner
"""

import subprocess
import sys
from datetime import datetime

def run_analytics(month=None, bucket="q-dev-monitoring-demo", region="us-east-1"):
    """Run analytics query and return results"""
    
    cmd = ["python3", "query_user_messages.py"]
    
    if month:
        cmd.append(str(month))
        cmd.append(bucket)
        cmd.append(region)
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error running analytics: {e}")
        return None

if __name__ == "__main__":
    current_month = datetime.now().month
    
    print("Running Q Developer Analytics...")
    output = run_analytics(month=current_month)
    
    if output:
        # Save to file
        filename = f"analytics_{datetime.now().strftime('%Y%m%d')}.txt"
        with open(filename, 'w') as f:
            f.write(output)
        print(f"Results saved to: {filename}")
    else:
        sys.exit(1)
```

## Output Formats

### Standard Console Output

```
Message Count Summary by User:
----------------------------------------------------------------------
User: user-abc123
Messages Sent: 156
Messages Interacted: 89
----------------------------------------------------------------------
User: user-def456
Messages Sent: 78
Messages Interacted: 45
----------------------------------------------------------------------
User: user-ghi789
Messages Sent: 34
Messages Interacted: 22
----------------------------------------------------------------------
```

### Redirected to File

```bash
# Save output to file
python3 query_user_messages.py > analytics_report.txt

# Append timestamp
python3 query_user_messages.py > "report_$(date +%Y%m%d_%H%M%S).txt"
```

### CSV Export (Modified Script)

To export as CSV, modify the display section in `query_user_messages.py`:

```python
# Add this after the existing display code
import csv

# Export to CSV
with open('user_analytics.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['User ID', 'Messages Sent', 'Messages Interacted'])
    
    for user_id, totals in sorted(user_totals.items(), key=lambda x: x[1]['sent'], reverse=True):
        writer.writerow([user_id, totals['sent'], totals['interacted']])

print("Data exported to user_analytics.csv")
```

## Error Scenarios

### No AWS Credentials

```bash
$ python3 query_user_messages.py
Q Developer Analytics Query
==============================
✗ AWS Access failed: Unable to locate credentials

To run this script, you need AWS access. Please do ONE of the following:
...
```

### Invalid Bucket Name

```bash
$ python3 query_user_messages.py
Q Developer Analytics Query
==============================
✓ AWS Access verified - Account: 506314646276, User: user-01

Enter S3 bucket name: invalid-bucket
Enter AWS region (default: us-east-1): 
Enter month (1-12) or press Enter for all months: 

Configuration:
  Bucket: invalid-bucket
  Region: us-east-1
  Month: All available data
--------------------------------------------------
Error processing metrics/AWSLogs/506314646276/QDeveloperLogs/by_user_analytic/: NoSuchBucket
Message Count Summary by User:
----------------------------------------------------------------------
```

### No Data Found

```bash
Configuration:
  Bucket: q-dev-monitoring-demo
  Region: us-east-1
  Month: 13/2025
--------------------------------------------------
Message Count Summary by User:
----------------------------------------------------------------------
```

## Integration Examples

### With AWS Lambda

```python
import json
import boto3
from query_user_messages import query_user_messages

def lambda_handler(event, context):
    """Lambda function to run Q Developer analytics"""
    
    month = event.get('month')
    bucket = event.get('bucket', 'q-dev-monitoring-demo')
    region = event.get('region', 'us-east-1')
    
    try:
        results = query_user_messages(month, bucket, region)
        
        return {
            'statusCode': 200,
            'body': json.dumps({
                'message': 'Analytics completed successfully',
                'user_count': len(results),
                'total_messages': sum(user['sent'] for user in results.values())
            })
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
```

### With Jupyter Notebook

```python
# Cell 1: Setup
import sys
sys.path.append('/path/to/q-dashboard')
from query_user_messages import query_user_messages

# Cell 2: Run Analysis
results = query_user_messages(month=8, bucket_name='q-dev-monitoring-demo')

# Cell 3: Data Visualization
import matplotlib.pyplot as plt
import pandas as pd

# Convert to DataFrame
df = pd.DataFrame.from_dict(results, orient='index')
df.reset_index(inplace=True)
df.columns = ['User', 'Messages Sent', 'Messages Interacted']

# Plot
plt.figure(figsize=(12, 6))
plt.bar(df['User'][:10], df['Messages Sent'][:10])
plt.title('Top 10 Users by Messages Sent')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```
