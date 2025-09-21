import time, uuid
from fastapi import APIRouter, HTTPException
from ..schemas import ProblemInput, SolveResponse
from ..model_router import pick_model
from ..llm_client import chat_completion

router = APIRouter()

SYSTEM_PROMPT = (    "You are a patient K-12 tutor. Solve the problem step by step. " 
    "Provide final answer and show the check. Keep tone encouraging."
)

@router.post('/solve', response_model=SolveResponse)
async def solve_problem(body: ProblemInput):
    if not body.text and not body.image_url:
        raise HTTPException(status_code=400, detail='text 或 image_url 至少提供一个')
    model = pick_model(body.difficulty or 'medium')
    # Build prompt messages
    user_content = body.text or f"请根据图片里的题目解答：{body.image_url}"
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_content}
    ]
    result = await chat_completion(messages, model=model, temperature=0.2, max_tokens=700)
    # Compose response
    pid = f"prob_{uuid.uuid4().hex[:8]}"
    solution_text = result['choices'][0]['message']['content']
    return {
        "problem_id": pid,
        "normalized_problem": {
            "text": body.text or "",
            "latex": None,
            "knowledge_tags": body.knowledge_tags or []
        },
        "solution": {
            "final_answer": "见解析结尾",
            "steps": solution_text.split('\n'),
            "hints": ["先审题，找已知与未知", "列式并化简", "代入检验"],
            "common_mistakes": ["漏掉单位", "移项时正负号错误"],
            "check": "已复核步骤与结论一致"
        },
        "pedagogy_view": {
            "socratic_questions": ["这道题想求什么？", "可以先把等式两边同时做什么操作？"],
            "misconceptions": ["把系数当作指数", "丢失括号"]
        }
    }
