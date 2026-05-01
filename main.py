import hashlib
import hmac
import base64
import json

def generate_signed_headers(api_key, api_secret, nonce, method, path, query_params=None, body=None):
    # Sort query parameters by key
    if query_params:
        sorted_query_params = sorted(query_params.items())
    else:
        sorted_query_params = []

    # Create request string
    request_string = f"{method}\n{path}\n{json.dumps(sorted_query_params)}\n{json.dumps(body)}"

    # Generate signature
    signature = hmac.new(api_secret.encode(), request_string.encode(), hashlib.sha256).digest()

    # Base64 encode signature
    encoded_signature = base64.b64encode(signature).decode()

    # Create signed headers
    signed_headers = {
        "api-key": api_key,
        "api-signature": f"HS256 {encoded_signature}",
        "api-nonce": nonce
    }

    return signed_headers
```

Kodni ishlatish uchun misol:

```python
api_key = "YOUR_API_KEY"
api_secret = "YOUR_API_SECRET"
nonce = "1234567890"
method = "GET"
path = "/path/to/resource"
query_params = {"param1": "value1", "param2": "value2"}
body = {"key": "value"}

signed_headers = generate_signed_headers(api_key, api_secret, nonce, method, path, query_params, body)
print(signed_headers)
