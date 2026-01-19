from langchain_openai import ChatOpenAI

async def get_llm(api_key: str, base_url: str, model: str = "gemini-3-flash-preview") -> ChatOpenAI:
    """
    动态初始化并返回一个 ChatOpenAI 实例。
    """
    # 确保 base_url 包含协议头
    if base_url and not base_url.startswith(("http://", "https://")):
        base_url = f"https://{base_url}"
        
    return ChatOpenAI(
        api_key=api_key,
        base_url=base_url,
        model=model,
        temperature=0
    )
