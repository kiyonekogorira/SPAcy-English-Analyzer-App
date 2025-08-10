from typing import List, Dict
from .data_models import Context, Interpretation, FeatureRichClause
from .utils import get_clause_id


class AnalysisReportGenerator:
    def __init__(self):
        pass

    def generate_word_level_analysis(self, context: Context) -> str:
        """
        単語レベルの分析（品詞）テキストを生成する。
        """
        analysis_parts = []
        for sent in context.sentences:
            for clause in sent.clauses:
                for token in clause.tokens:
                    analysis_parts.append(f"- {token.text} ({token.pos_})")
        return "\n".join(analysis_parts)

    def generate_phrase_clause_level_analysis(self, context: Context) -> str:
        """
        句・節レベルの分析テキストを生成する。
        """
        analysis_parts = []
        for sent_idx, sent in enumerate(context.sentences):
            analysis_parts.append(f'Sentence {sent_idx + 1}: "{sent.text}"')
            for clause_idx, clause in enumerate(sent.clauses):
                analysis_parts.append(
                    f'  - Clause {clause_idx + 1}: "{clause.text}" (Type: {clause.clause_type})'
                )
        return "\n".join(analysis_parts)

    def generate_sentence_level_analysis(
        self,
        context: Context,
        interpretations_by_clause: Dict[int, List[Interpretation]],
    ) -> str:
        """
        文全体の分析テキストを生成する。
        """
        analysis_parts = []
        analysis_parts.append(f"文の数: {len(context.sentences)}")

        for sent_idx, sentence in enumerate(context.sentences):
            analysis_parts.append(f"--- Sentence {sent_idx + 1} ---")
            if len(sentence.clauses) == 1:
                analysis_parts.append("文の構造: 単文")
            else:
                analysis_parts.append(
                    f"文の構造: 複文/重文 (節の数: {len(sentence.clauses)})"
                )

            for clause_idx, clause in enumerate(sentence.clauses):
                clause_id = get_clause_id(sent_idx, clause_idx)
                interpretations = interpretations_by_clause.get(clause_id, [])
                if interpretations:
                    best_interpretation = interpretations[0]
                    analysis_parts.append(
                        f"  Clause {clause_idx + 1} ({clause.text}): {best_interpretation.pattern_name}"
                    )
                else:
                    analysis_parts.append(
                        f"  Clause {clause_idx + 1} ({clause.text}): 解釈なし"
                    )
        return "\n".join(analysis_parts)

    def generate_verb_details(
        self, fr_clauses_by_clause: Dict[int, FeatureRichClause]
    ) -> str:
        """
        動詞の詳細テキストを生成する。
        """
        analysis_parts = []
        for clause_id, fr_clause in fr_clauses_by_clause.items():
            if fr_clause.main_verb:
                morph_info = []
                if fr_clause.morph_features.get("Tense"):
                    morph_info.append(f"時制: {fr_clause.morph_features['Tense']}")
                if fr_clause.morph_features.get("Aspect"):
                    morph_info.append(f"相: {fr_clause.morph_features['Aspect']}")
                if fr_clause.morph_features.get("VerbForm"):
                    morph_info.append(
                        f"動詞の形: {fr_clause.morph_features['VerbForm']}"
                    )
                if fr_clause.morph_features.get("Voice"):
                    morph_info.append(f"態: {fr_clause.morph_features['Voice']}")

                analysis_parts.append(f"- 動詞: {fr_clause.main_verb.text}")
                if morph_info:
                    analysis_parts.append(f"  情報: {', '.join(morph_info)}")
            else:
                analysis_parts.append(f"- 動詞なし (Clause ID: {clause_id})")
        return "\n".join(analysis_parts)

    def generate_modification_structure(self, context: Context) -> str:
        """
        修飾構造テキストを生成する。
        """
        analysis_parts = []
        for sent_idx, sentence in enumerate(context.sentences):
            analysis_parts.append(f"--- Sentence {sent_idx + 1} ---")
            for clause_idx, clause in enumerate(sentence.clauses):
                analysis_parts.append(f"  Clause {clause_idx + 1} ({clause.text}):")
                # 簡易的な修飾関係の表示
                for token in clause.tokens:
                    if token.dep_ == "advmod":
                        analysis_parts.append(
                            f"    - {token.text} (副詞) が {token.head.text} を修飾"
                        )
                    elif token.dep_ == "amod":
                        analysis_parts.append(
                            f"    - {token.text} (形容詞) が {token.head.text} を修飾"
                        )
                    elif token.dep_ == "relcl":
                        analysis_parts.append(
                            f"    - {token.text} (関係節) が {token.head.text} を修飾"
                        )
                    elif token.dep_ == "prep":
                        analysis_parts.append(
                            f"    - {token.text} (前置詞) が {token.head.text} に関連"
                        )
        return "\n".join(analysis_parts)

    def generate_semantic_roles(
        self, fr_clauses_by_clause: Dict[int, FeatureRichClause]
    ) -> str:
        """
        意味的役割テキストを生成する。
        """
        analysis_parts = []
        for clause_id, fr_clause in fr_clauses_by_clause.items():
            analysis_parts.append(
                f"--- Clause ID: {clause_id} ({fr_clause.clause.text}) ---"
            )
            if fr_clause.subject_candidates:
                analysis_parts.append(
                    f"  行為者/経験者 (Agent/Experiencer): {', '.join([t.text for t in fr_clause.subject_candidates])}"
                )
            if fr_clause.main_verb:
                analysis_parts.append(f"  動作 (Action): {fr_clause.main_verb.text}")
            if fr_clause.object_candidates:
                analysis_parts.append(
                    f"  対象 (Theme): {', '.join([t.text for t in fr_clause.object_candidates])}"
                )
            if fr_clause.complement_candidates:
                analysis_parts.append(
                    f"  補足 (Complement): {', '.join([t.text for t in fr_clause.complement_candidates])}"
                )
            if fr_clause.is_passive:
                analysis_parts.append("  態: 受動態")
            else:
                analysis_parts.append("  態: 能動態")
        return "\n".join(analysis_parts)
