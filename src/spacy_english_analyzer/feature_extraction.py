from typing import List
from spacy.tokens import Token
from .data_models import Clause, FeatureRichClause


def _find_conjuncts(token: Token) -> List[Token]:
    """
    トークンに接続詞(conj)で繋がれたトークンを再帰的に探し、リストで返す。
    """
    conjuncts = [token]
    for child in token.children:
        if child.dep_ == "conj":
            conjuncts.extend(_find_conjuncts(child))
    return conjuncts


def _remove_duplicates_and_preserve_order(tokens: List[Token]) -> List[Token]:
    """
    トークンリストから重複を削除し、元の順序を保持する。
    """
    return list(dict.fromkeys(tokens))


def extract_features(clause: Clause) -> FeatureRichClause:
    """
    Clauseオブジェクトから深層特徴を抽出する。
    文全体のトークンを精査し、拡充した依存関係リストと特殊ルールで特徴を捉える。
    """
    main_verb = None
    morph_features = {}
    is_passive = False

    # 1. 主動詞を特定
    for token in clause.tokens:
        if token.dep_ == "ROOT" and token.pos_ in ["VERB", "AUX"]:
            main_verb = token
            break  # 見つかったらループを抜ける

    # 2. 主動詞が見つかった場合のみ、形態素情報と受動態を判定
    if main_verb:
        morph_features = main_verb.morph.to_dict()
        for child in main_verb.children:
            if child.dep_ == "auxpass":
                is_passive = True
                break

    subject_candidates = []
    object_candidates = []
    complement_candidates = []

    # 2. 文全体のトークンをループして候補を抽出
    for token in clause.tokens:
        # 主語
        if token.dep_ in ["nsubj", "nsubjpass"]:
            subject_candidates.extend(_find_conjuncts(token))

        # 目的語
        if token.dep_ in ["dobj", "iobj", "dative"]:
            object_candidates.extend(_find_conjuncts(token))

        # 補語
        if token.dep_ in ["acomp", "xcomp", "attr", "oprd", "ccomp"]:
            complement_candidates.extend(_find_conjuncts(token))
            # SVOC特殊ルール: 補語の主語は、文全体の目的語である
            for child in token.children:
                if child.dep_ == "nsubj":
                    object_candidates.extend(_find_conjuncts(child))

    # 候補リストから重複を削除
    subject_candidates = _remove_duplicates_and_preserve_order(subject_candidates)
    object_candidates = _remove_duplicates_and_preserve_order(object_candidates)
    complement_candidates = _remove_duplicates_and_preserve_order(complement_candidates)

    # 主語と目的語の重複を解消（SVOCなどで目的語が主語として検出される場合があるため）
    subject_candidates = [
        subj for subj in subject_candidates if subj not in object_candidates
    ]

    # 主語の形態素情報を抽出 (追加部分)
    subject_morph_features = {}
    if subject_candidates:
        # 最初の主語候補の形態素情報を取得
        subject_morph_features = subject_candidates[0].morph.to_dict()

    return FeatureRichClause(
        clause=clause,
        main_verb=main_verb,
        subject_candidates=subject_candidates,
        object_candidates=object_candidates,
        complement_candidates=complement_candidates,
        morph_features=morph_features,
        subject_morph_features=subject_morph_features,  # 新しいフィールドを追加
        is_passive=is_passive,
    )


# テスト用の簡易的な実行
if __name__ == "__main__":
    import spacy
    from .data_models import Clause

    nlp = spacy.load("en_core_web_sm")

    def create_clause(text: str) -> Clause:
        doc = nlp(text)
        return Clause(
            text=text,
            tokens=list(doc),
            clause_type="main",
            start_token_idx=0,
            end_token_idx=len(doc) - 1,
        )

    def print_features(clause: Clause):
        features = extract_features(clause)
        print(f'\n--- Analyzing: "{clause.text}" ---')
        print(
            f"  Main Verb: {features.main_verb.text if features.main_verb else 'N/A'}"
        )
        print(
            f"  Subjects: {[t.text for t in sorted(features.subject_candidates, key=lambda x: x.i)]}"
        )
        print(
            f"  Objects: {[t.text for t in sorted(features.object_candidates, key=lambda x: x.i)]}"
        )
        print(
            f"  Complements: {[t.text for t in sorted(features.complement_candidates, key=lambda x: x.i)]}"
        )
        print(f"  Is Passive: {features.is_passive}")

    test_sentences = [
        "I eat apples.",
        "She is happy.",
        "The book was written by him.",
        "He gave her a book.",
        "They made him captain.",
        "You and I will go there.",
        "He bought apples, oranges, and bananas.",
    ]

    for text in test_sentences:
        clause = create_clause(text)
        print_features(clause)
