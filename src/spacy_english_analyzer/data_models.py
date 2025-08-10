from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Callable
from spacy.tokens import Token


# 第1層: テキスト分解エンジン の出力
@dataclass
class Clause:
    text: str
    tokens: List[Token]  # spaCy Tokenオブジェクトのリストを想定
    clause_type: str  # 例: "main", "subordinate", "non-finite"
    start_token_idx: int
    end_token_idx: int
    # 親となるSentenceへの参照や、文脈内の位置情報など、必要に応じて追加


@dataclass
class Sentence:
    text: str
    start_char_idx: int
    end_char_idx: int
    clauses: List[Clause] = field(default_factory=list)


@dataclass
class Context:
    raw_text: str
    sentences: List[Sentence] = field(default_factory=list)
    # 照応解析などのための追加情報


# 第2層: 深層特徴抽出 の出力
@dataclass
class FeatureRichClause:
    clause: Clause
    main_verb: Optional[Token]  # spaCy Tokenオブジェクト
    subject_candidates: List[Token]  # spaCy Tokenオブジェクトのリスト
    object_candidates: List[Token]  # spaCy Tokenオブジェクトのリスト (dobj, iobj)
    complement_candidates: List[
        Token
    ]  # spaCy Tokenオブジェクトのリスト (acomp, xcomp, attr, oprd)
    morph_features: Dict[str, Any]  # 例: {"Tense": "past", "VerbForm": "fin"}
    subject_morph_features: Dict[str, Any] = field(
        default_factory=dict
    )  # New field for subject morphology
    is_passive: bool = False
    # その他の抽出された特徴 (単語ベクトル、構文的ヒントなど)


# 第3層: マルチパターン評価＆スコアリングエンジン の入力/出力
@dataclass
class Pattern:
    name: str
    type: str  # "Correct" or "Error"
    priority: int
    elements: List[Dict[str, Any]]  # 例: [{"role": "S", "dep": "nsubj"}]
    scoring: Dict[
        str, Any
    ]  # 例: {"base_score": 100, "element_completeness_weight": 1.5}
    validator: Optional[Callable[..., Any]] = None  # 検証関数への参照 (callable)
    description: Optional[str] = None  # エラーパターンの説明など


@dataclass
class Interpretation:
    pattern_name: str
    score: float
    is_error: bool
    error_description: Optional[str] = None
    # この解釈が導き出した文型、主要要素の特定など、UI表示に必要な情報


# 第4層: 統合的・教育的アウトプット生成 の出力
@dataclass
class FinalAnalysisResult:
    context: Context
    interpretations_by_clause: Dict[
        int, List[Interpretation]
    ]  # ClauseのIDやインデックスをキーに
    overall_text_type: str  # 例: "Simple Sentence", "Compound Sentence"
    pedagogical_explanation: str  # ユーザー向けの解説文
    ui_data: Dict[str, Any]  # UI描画に必要なデータ (ハイライト情報、ツリー構造JSONなど)
