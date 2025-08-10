from typing import Any, Dict

CLAUSE_ID_OFFSET = 1000


def get_clause_id(sent_idx: int, clause_idx: int) -> int:
    """
    簡易的な節IDを生成する。
    """
    return sent_idx * CLAUSE_ID_OFFSET + clause_idx


def create_highlight_entry(token: Any, color: str, role: str) -> Dict[str, Any]:
    """
    UIハイライト用の辞書エントリを作成する。
    """
    return {
        "text": token.text,
        "start_char": token.idx,
        "end_char": token.idx + len(token.text),
        "color": color,
        "role": role,
    }
