import yaml
from typing import List, Dict, Any, Optional, Tuple
from spacy.tokens import Token
from .data_models import FeatureRichClause, Pattern, Interpretation
from .config import PATTERNS_FILE_PATH

# ロールの定数
ROLE_SUBJECT = "S"
ROLE_VERB = "V"
ROLE_OBJECT1 = "O1"
ROLE_OBJECT2 = "O2"
ROLE_COMPLEMENT = "C"


class PatternMatcher:
    def __init__(self, patterns_file: str = PATTERNS_FILE_PATH):
        self.patterns = self._load_patterns(patterns_file)

    def _check_element_match(
        self, element_def: Dict[str, Any], fr_clause: FeatureRichClause
    ) -> Tuple[bool, Optional[List[Token]], Optional[Dict[str, Any]], Optional[str]]:
        """
        単一のパターン要素がFeatureRichClauseに適合するかをチェックする。
        適合する場合、対象トークン、形態素情報、タグを返す。
        """
        role = element_def.get("role")
        dep = element_def.get("dep")
        morph_tag_pattern = element_def.get("morph_tag")
        lemma = element_def.get("lemma")
        morph_features_pattern = element_def.get("morph_features")
        clause_type_pattern = element_def.get("clause_type")

        target_tokens = []
        target_morph_features = {}
        target_tag = None

        # Assign target based on role
        if role == ROLE_SUBJECT:
            if fr_clause.subject_candidates:
                target_tokens = fr_clause.subject_candidates
                target_morph_features = fr_clause.subject_morph_features
                target_tag = fr_clause.subject_candidates[0].tag_
            else:
                return False, None, None, None
        elif role == ROLE_VERB:
            if fr_clause.main_verb:
                target_tokens = [fr_clause.main_verb]
                target_morph_features = fr_clause.morph_features
                target_tag = fr_clause.main_verb.tag_
            else:
                return False, None, None, None
        elif role == ROLE_OBJECT1 or role == ROLE_OBJECT2:
            if fr_clause.object_candidates:
                target_tokens = fr_clause.object_candidates
            else:
                return False, None, None, None
        elif role == ROLE_COMPLEMENT:
            if fr_clause.complement_candidates:
                target_tokens = fr_clause.complement_candidates
            else:
                return False, None, None, None

        # Check dependency (dep) if specified
        if dep:
            if not any(t.dep_ == dep for t in target_tokens):
                return False, None, None, None

        # Check morph_features_pattern
        if morph_features_pattern:
            all_morph_features_match = True
            for key, value in morph_features_pattern.items():
                if target_morph_features.get(key) != value:
                    all_morph_features_match = False
                    break
            if not all_morph_features_match:
                return False, None, None, None

        # Check morph_tag_pattern (list of tags) - only if target_tag is not None
        if morph_tag_pattern and target_tag:
            if target_tag not in morph_tag_pattern:
                return False, None, None, None

        # Check lemma (only for verb role currently)
        if lemma and role == ROLE_VERB:
            if not fr_clause.main_verb or fr_clause.main_verb.lemma_ != lemma:
                return False, None, None, None

        # Check clause_type_pattern
        if clause_type_pattern:
            if fr_clause.clause.clause_type != clause_type_pattern:
                return False, None, None, None

        return True, target_tokens, target_morph_features, target_tag

    def _load_patterns(self, patterns_file: str) -> List[Pattern]:
        """
        YAMLファイルからパターンをロードする。
        """
        try:
            with open(patterns_file, "r", encoding="utf-8") as f:
                patterns_data = yaml.safe_load(f)
        except FileNotFoundError:
            print(
                f"Error: Patterns file not found at {patterns_file}. Please ensure 'patterns.yaml' exists in the project root."
            )
            return []  # Return empty list if file not found

        loaded_patterns = []
        for p_data in patterns_data:
            # validatorは現時点ではNoneとしておく
            loaded_patterns.append(
                Pattern(
                    name=p_data["pattern_name"],
                    type=p_data["type"],
                    priority=p_data["priority"],
                    elements=p_data["elements"],
                    scoring=p_data["scoring"],
                    description=p_data.get("description"),
                )
            )
        # 優先度が高い順にソート
        loaded_patterns.sort(key=lambda p: p.priority, reverse=True)
        return loaded_patterns

    def evaluate_clause(self, fr_clause: FeatureRichClause) -> List[Interpretation]:
        """
        FeatureRichClauseに対して全てのパターンを評価し、Interpretationのリストを返す。
        """
        interpretations = []

        for pattern in self.patterns:
            score = self._calculate_score(fr_clause, pattern)
            if score > 0:  # スコアが0より大きい場合のみ解釈として追加
                interpretations.append(
                    Interpretation(
                        pattern_name=pattern.name,
                        score=score,
                        is_error=(pattern.type == "Error"),
                        error_description=pattern.description,
                    )
                )

        # スコアが高い順にソート
        interpretations.sort(key=lambda i: i.score, reverse=True)
        return interpretations

    def _calculate_score(self, fr_clause: FeatureRichClause, pattern: Pattern) -> float:
        """
        FeatureRichClauseがパターンにどれだけ適合するかスコアを計算する。
        """
        base_score = pattern.scoring.get("base_score", 0)
        element_completeness_weight = pattern.scoring.get(
            "element_completeness_weight", 1.0
        )

        matched_elements_count = 0
        is_match = True

        # パターンの要素をチェック
        for element_def in pattern.elements:
            is_element_match, _, _, _ = self._check_element_match(
                element_def, fr_clause
            )
            if not is_element_match:
                is_match = False
                break
            matched_elements_count += 1

        # パターンにis_passive_flagが設定されている場合、fr_clauseのis_passiveと一致するかチェック
        if pattern.scoring.get("is_passive_flag") is not None:
            if pattern.scoring["is_passive_flag"] != fr_clause.is_passive:
                is_match = False

        if not is_match:
            return 0  # パターンに適合しない場合はスコア0

        # 基本スコアに要素の完全性によるボーナスを加算
        score = base_score + (matched_elements_count * element_completeness_weight)

        return score


# テスト用の簡易的な実行
if __name__ == "__main__":
    import spacy
    from spacy_english_analyzer.text_decomposition import decompose_text
    from spacy_english_analyzer.feature_extraction import extract_features

    # テスト用にnlpオブジェクトをロード
    test_nlp = spacy.load("en_core_web_sm")  # テスト用にロード

    matcher = PatternMatcher()

    test_sentences = [
        "I eat apples.",  # SVO
        "She is happy.",  # SVC
        "He gave her a book.",  # SVOO
        "They made him captain.",  # SVOC
        "The book was written by him.",  # Passive
        "Apples is good.",  # SVA Error
        "Go home.",  # SV (implied subject)
        "She sings.",  # SV
        "When I arrived at the station, she was reading a book that I had given her last week.",  # Complex sentence
    ]

    for text in test_sentences:
        print(f'\n--- Analyzing: "{text}" ---')
        context = decompose_text(text, test_nlp)

        # 各節を対象とする
        for sent_idx, sentence in enumerate(context.sentences):
            for clause_idx, clause in enumerate(sentence.clauses):
                print(
                    f"  Analyzing Clause: {clause.text} (Type: {clause.clause_type})\n"
                )
                fr_clause = extract_features(clause)
                interpretations = matcher.evaluate_clause(fr_clause)

                if interpretations:
                    print("    Interpretations (ranked by score):")
                    for interp in interpretations:
                        print(
                            f"      - Pattern: {interp.pattern_name}, Score: {interp.score}, Error: {interp.is_error}, Desc: {interp.error_description}"
                        )
                else:
                    print("    No interpretations found.\n")
        else:
            print("Could not extract clause for analysis.\n")
