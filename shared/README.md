# Shared Utilities

Common utilities and libraries used across analytics and dashboard components.

## Planned Components

- **AWS Clients**: Reusable boto3 client configurations
- **Data Models**: Common data structures for user analytics
- **Utilities**: Helper functions for data processing
- **Configuration**: Shared configuration management

## Usage

```python
# Example usage (when implemented)
from shared.aws_clients import get_s3_client, get_identity_store_client
from shared.models import UserAnalytics
from shared.utils import format_username
```

This will help avoid code duplication between analytics script and dashboard backend.
