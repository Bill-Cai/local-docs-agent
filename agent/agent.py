from agent.logger import Logger


class DocAgent:
    def __init__(self, retriever, llm, logger=None):
        self.retriever = retriever
        self.llm = llm
        self.logger = logger or Logger("DocAgent")

    def ask(self, question):
        self.logger.info(f"User question: {question}")

        docs = self.retriever.search(question, top_k=3)
        context = "\n\n".join(docs)
        self.logger.info(f"Retrieved context: {context}")

        prompt = f"已知文档内容如下：\n{context}\n\n请根据上述内容回答：{question}"
        answer = self.llm.chat(prompt)
        self.logger.info(f"Agent answer: {answer}")

        return answer
