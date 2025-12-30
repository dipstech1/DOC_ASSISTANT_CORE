from prompts.qna import v1, v2

PROMPT_REGISTRY = {
    v1.VERSION : v1.SYSTEM_PROMPT,
    v2.VERSION : v2.SYSTEM_PROMPT
}

DEFAULT_VERSION = v1.VERSION

def get_qna_prompt(version:str = DEFAULT_VERSION):
    if version not in PROMPT_REGISTRY:
        raise ValueError(f"Unknown prompt version : {version}")
    return PROMPT_REGISTRY[version]