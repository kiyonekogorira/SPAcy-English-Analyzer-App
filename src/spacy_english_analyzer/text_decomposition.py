import spacy
from typing import List, Any
from spacy.tokens import Token, Span

from spacy_english_analyzer.data_models import Context, Sentence, Clause


def _is_subordinating_conjunction_or_relcl(token: Token) -> bool:
    return token.dep_ == "mark" or token.pos_ == "SCONJ" or token.dep_ == "relcl"


def _is_relative_pronoun_clause_start(token: Token) -> bool:
    return (
        token.pos_ == "PRON"
        and token.dep_ in ["nsubj", "dobj", "pobj"]
        and token.head.pos_ == "VERB"
    )


# spaCyモデルのロードはmain.pyで行い、nlp_modelとして渡される


def decompose_text(raw_text: str, nlp_model: Any) -> Context:
    """
    生テキストを文、節に分解し、Contextオブジェクトを生成する。
    """
    doc = nlp_model(raw_text)
    context = Context(raw_text=raw_text)

    for spacy_sent in doc.sents:
        sentence = Sentence(
            text=spacy_sent.text,
            start_char_idx=spacy_sent.start_char,
            end_char_idx=spacy_sent.end_char,
        )

        clauses_in_sentence = find_clauses_in_sentence(spacy_sent)
        sentence.clauses = clauses_in_sentence
        context.sentences.append(sentence)

    return context


def find_clauses_in_sentence(spacy_sent: Span) -> List[Clause]:
    """
    spaCyの文オブジェクトから節を抽出し、Clauseオブジェクトのリストを返す。
    主節、副詞節、関係節などを識別する。
    """
    clauses = []
    tokens = list(spacy_sent)

    # 節の開始点候補を見つける
    clause_starts_indices = set()
    clause_starts_indices.add(0)  # 文の開始は常に節の開始

    for i, token in enumerate(tokens):
        # 従属接続詞 (mark) や関係詞 (relcl, acl) を節の開始点とする
        if token.dep_ == "mark" or token.dep_ == "relcl" or token.dep_ == "acl":
            clause_starts_indices.add(i)

        # 等位接続詞 (cc) の後の節 (簡易的な検出)
        if (
            token.dep_ == "cc"
            and i + 1 < len(tokens)
            and tokens[i + 1].pos_ in ["NOUN", "PRON", "VERB"]
        ):
            clause_starts_indices.add(i + 1)

        # 関係代名詞 (nsubj, dobj, pobj など) が節の開始となる場合
        if _is_relative_pronoun_clause_start(token):
            # 関係代名詞が文頭にあるか、直前に句読点がある場合
            if i == 0 or (
                i > 0 and tokens[i - 1].is_punct and tokens[i - 1].text == ","
            ):
                clause_starts_indices.add(i)

    sorted_clause_starts = sorted(list(clause_starts_indices))

    # 抽出された開始点に基づいて節を生成
    for i, start_idx in enumerate(sorted_clause_starts):
        end_idx = (
            sorted_clause_starts[i + 1]
            if i + 1 < len(sorted_clause_starts)
            else len(tokens)
        )

        clause_span = spacy_sent[start_idx:end_idx]
        clause_text = clause_span.text
        clause_type = "unknown"

        # 節のタイプ判定
        # 文の最初の節の判定ロジックを修正
        if start_idx == 0:
            # 文全体が単一の節で、従属接続詞や関係詞で始まらない場合
            if not _is_subordinating_conjunction_or_relcl(clause_span[0]):
                clause_type = "main"
            else:  # 文頭が従属節の場合
                # 名詞節 (Complement Clause) の判定を優先
                if clause_span[0].dep_ == "mark" and clause_span[0].head.dep_ in [
                    "ccomp",
                    "csubj",
                ]:
                    clause_type = "noun_clause"
                elif _is_subordinating_conjunction_or_relcl(clause_span[0]):
                    clause_type = "adverbial"
                elif clause_span[0].dep_ == "relcl":
                    clause_type = "relative"
                else:
                    clause_type = "unknown"
        # 文の途中の節の判定ロジック
        else:
            # 名詞節 (Complement Clause) の判定を優先
            if clause_span[0].dep_ == "mark" and clause_span[0].head.dep_ in [
                "ccomp",
                "csubj",
            ]:
                clause_type = "noun_clause"
            elif _is_subordinating_conjunction_or_relcl(clause_span[0]):
                clause_type = "adverbial"  # 副詞節
            elif _is_relative_pronoun_clause_start(clause_span[0]):
                clause_type = "relative"  # 関係節
            elif (
                clause_span[0].dep_ == "cc" and clause_span[0].head.pos_ == "VERB"
            ):  # 等位接続詞の後の節
                clause_type = "coordinate"  # 等位節
            else:
                clause_type = "unknown"  # デフォルト

        clauses.append(
            Clause(
                text=clause_text,
                tokens=list(clause_span),
                clause_type=clause_type,
                start_token_idx=clause_span[0].i,
                end_token_idx=clause_span[-1].i,
            )
        )

    # 主節が正しく特定されていない場合のフォールバック
    if not any(c.clause_type == "main" for c in clauses) and len(clauses) > 0:
        # 最も長い節を主節と仮定する（簡易的なフォールバック）
        main_candidate = max(clauses, key=lambda c: len(c.tokens))
        main_candidate.clause_type = "main"

    return clauses


# テスト用の簡易的な実行
if __name__ == "__main__":
    # テスト用にnlpオブジェクトをロード
    test_nlp = spacy.load("en_core_web_sm")  # テスト用にロード

    text = "When I arrived at the station, she was reading a book that I had given her last week."
    context = decompose_text(text, test_nlp)
    print(f"Raw Text: {context.raw_text}")
    for sent in context.sentences:
        print(f"  Sentence: {sent.text}")
        for clause in sent.clauses:
            print(f"    Clause: {clause.text} (Type: {clause.clause_type})")
            # print(f"      Tokens: {[t.text for t in clause.tokens]}")

    text2 = "I think that he is a genius, and he studies English very hard."
    context2 = decompose_text(text2, test_nlp)
    print(f"\nRaw Text: {context2.raw_text}")
    for sent in context2.sentences:
        print(f"  Sentence: {sent.text}")
        for clause in sent.clauses:
            print(f"    Clause: {clause.text} (Type: {clause.clause_type})")
