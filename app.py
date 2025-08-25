import os
from dotenv import load_dotenv
from agent.retriever import Retriever
from agent.llm import DeepSeekLLM
from agent.agent import DocAgent
from agent.logger import Logger

load_dotenv()


def main():
    logger = Logger("MainAgent")

    retriever = Retriever(docs_dir='local-docs', logger=logger)

    api_url = 'https://api.deepseek.com/chat/completions'
    api_key = os.getenv("DEEPSEEK_API_KEY")
    llm = DeepSeekLLM(api_url=api_url, api_key=api_key, logger=logger)

    agent = DocAgent(retriever, llm, logger=logger)

    print("欢迎使用本地文档问答 Agent。输入你的问题：")

    while True:
        q = input(">> ")
        if q.strip().lower() in ['exit', 'quit']:
            break
        answer = agent.ask(q)
        print("答：", answer)


if __name__ == '__main__':
    main()
