class ErrorClassifier:
    @staticmethod
    def classify(error_type):
        """
        根据错误类型判断处理策略

        返回：
        retry:
            可以自动重试

        llm_fix:
            需要LLM重新调整参数

        explain:
            无法修复，直接解释

        unknown:
            未知错误
        """
        # =====================
        # 临时性错误
        # 可以重新尝试
        # =====================
        retry_errors = ["TimeoutError", "ConnectionError", "RateLimitError"]

        # =====================
        # 参数/理解错误
        # 交给LLM重新分析
        # =====================
        llm_fix_errors = ["NameError", "SyntaxError", "TypeError"]

        # =====================
        # 不可恢复错误
        # 直接解释
        # =====================
        explain_errors = ["ZeroDivisionError", "PermissionError", "ValueError"]

        # 网络类错误
        if error_type in retry_errors:
            return "retry"
        # 参数/表达式错误
        if error_type in llm_fix_errors:
            return "llm_fix"
        # 数学逻辑错误
        if error_type in explain_errors:
            return "explain"
        return "unknown"
