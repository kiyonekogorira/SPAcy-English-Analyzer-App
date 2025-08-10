from typing import List, Dict, Optional
from .data_models import Context, Interpretation, FeatureRichClause, Clause
from spacy.tokens import Token  # Token型をインポート
from .utils import get_clause_id

# 時制の定数
TENSE_PAST = "Past"
TENSE_PRES = "Pres"


def _find_clause_id_for_token(token: Token, context: Context) -> Optional[int]:
    """
    指定されたトークンが属する節のIDを見つける。
    """
    # まず、トークンが属するspaCyの文を見つける
    spacy_sent = token.sent

    # そのspaCyの文に対応するContext内のSentenceオブジェクトを見つける
    target_sentence = None
    for s in context.sentences:
        # SentenceオブジェクトのテキストとspaCyの文のテキストが一致するか、
        # または開始・終了文字インデックスが一致するかで判断
        if (
            s.text == spacy_sent.text
            and s.start_char_idx == spacy_sent.start_char
            and s.end_char_idx == spacy_sent.end_char
        ):
            target_sentence = s
            break

    if target_sentence:
        # 見つかったSentenceオブジェクト内の節をループし、トークンが含まれる節を探す
        for c_idx, c in enumerate(target_sentence.clauses):
            if token in c.tokens:
                # Sentenceのインデックスは、Context.sentencesから見つける必要がある
                sent_idx = context.sentences.index(target_sentence)
                return get_clause_id(sent_idx, c_idx)
    return None


def _add_or_update_interpretation(
    updated_interpretations: Dict[int, List[Interpretation]],
    clause_id: int,
    new_interpretation: Interpretation,
):
    current_interpretations = updated_interpretations.get(clause_id, [])
    added = False
    for i, interp in enumerate(current_interpretations):
        if interp.is_error and interp.score < new_interpretation.score:
            current_interpretations[i] = (
                new_interpretation  # より高いスコアのエラーで置き換え
            )
            added = True
            break
    if not added:
        current_interpretations.insert(0, new_interpretation)  # 先頭に追加して優先
    updated_interpretations[clause_id] = current_interpretations


def _build_fr_clause_map(
    context: Context, all_fr_clauses_by_clause: Dict[int, FeatureRichClause]
) -> Dict[int, FeatureRichClause]:
    """
    節IDからFeatureRichClauseへのマッピングを構築する。
    """
    fr_clause_map: Dict[int, FeatureRichClause] = {}
    for sent_idx, sentence in enumerate(context.sentences):
        for clause_idx, clause in enumerate(sentence.clauses):
            clause_id = get_clause_id(sent_idx, clause_idx)
            fr_clause = all_fr_clauses_by_clause.get(clause_id)
            if fr_clause is not None:
                fr_clause_map[clause_id] = fr_clause
    return fr_clause_map


def _check_subordinate_clause_tense(
    clause: Clause,
    clause_id: int,
    current_fr_clause: FeatureRichClause,
    fr_clause_map: Dict[int, FeatureRichClause],
    context: Context,
    updated_interpretations: Dict[int, List[Interpretation]],
):
    """
    従属節の時制の一致をチェックし、必要に応じてエラーを追加する。
    """
    current_verb_tense = current_fr_clause.morph_features.get("Tense")
    current_verb_token = current_fr_clause.main_verb

    if clause.clause_type in ["noun_clause", "adverbial", "relative"]:
        head_token = current_verb_token.head # type: ignore
        if head_token is None:
            return
        head_clause_id = _find_clause_id_for_token(head_token, context)

        if head_clause_id is not None and head_clause_id != clause_id:
            head_fr_clause = fr_clause_map.get(head_clause_id)
            if head_fr_clause and head_fr_clause.main_verb:
                head_verb_tense = head_fr_clause.morph_features.get("Tense")

                if head_verb_tense == TENSE_PAST and current_verb_tense == TENSE_PRES:
                    error_interpretation = Interpretation(
                        pattern_name="Tense_Error_PastMainPresentSub",
                        score=170.0,
                        is_error=True,
                        error_description="時制の一致に問題がある可能性があります。主節が過去なのに従属節が現在です。",
                    )
                    _add_or_update_interpretation(
                        updated_interpretations, clause_id, error_interpretation
                    )


def check_tense_agreement(
    context: Context,
    all_interpretations_by_clause: Dict[int, List[Interpretation]],
    all_fr_clauses_by_clause: Dict[int, FeatureRichClause],
) -> Dict[int, List[Interpretation]]:
    """
    複数の節にまたがる時制の一致の誤りをチェックし、エラーの解釈を追加する。
    """
    updated_interpretations = all_interpretations_by_clause.copy()
    fr_clause_map = _build_fr_clause_map(context, all_fr_clauses_by_clause)

    for sent_idx, sentence in enumerate(context.sentences):
        for clause_idx, clause in enumerate(sentence.clauses):
            clause_id = get_clause_id(sent_idx, clause_idx)
            current_fr_clause = fr_clause_map.get(clause_id)

            if not current_fr_clause or not current_fr_clause.main_verb:
                continue

            _check_subordinate_clause_tense(
                clause,
                clause_id,
                current_fr_clause,
                fr_clause_map,
                context,
                updated_interpretations,
            )

    return updated_interpretations
