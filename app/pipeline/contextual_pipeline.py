class ContextualPipeline:
    MIN_TEXTS = 10

    def run(self, texts: list[str]):
        if len(texts) < self.MIN_TEXTS:
            return {
                "ready": False,
                "contexts": []
            }

        return {
            "ready": True,
            "contexts": texts
        }
