from aiolimiter import AsyncLimiter

# 5 requests per second
rate_limiter = AsyncLimiter(5, 1)