import openai


class RetryPolicy:
    @staticmethod
    def should_retry(error):
        # 用 [ ] → list（列表）
        # 用 ( ) → tuple（元组）
        retry_errors = (
            openai.APIConnectionError,
            openai.APITimeoutError,
            openai.RateLimitError,
        )

        # 判断：error是不是这些类型之一
        return isinstance(error, retry_errors)
