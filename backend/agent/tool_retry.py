class ToolRetryManager:
    def __init__(self, max_retries=2):
        self.max_retries = max_retries

    def should_retry(self, retry_count):
        """
        判断是否还能重试
        """

        return retry_count < self.max_retries
