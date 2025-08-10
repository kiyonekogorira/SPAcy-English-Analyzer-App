from typing import List, Dict, Optional
from .data_models import (
    Context,
    Interpretation,
    FinalAnalysisResult,
    Clause,
    FeatureRichClause,
)
from .utils import get_clause_id, create_highlight_entry
from .analysis_report_generator import AnalysisReportGenerator


class OutputGenerator:
    def __init__(self):
        self.report_generator = AnalysisReportGenerator()

    def generate_output(
        self,
        context: Context,
        interpretations_by_clause: Dict[int, List[Interpretation]],
        fr_clauses_by_clause: Dict[
            int, FeatureRichClause
        ],  # FeatureRichClauseの情報を追加
    ) -> FinalAnalysisResult:
        """
        解析結果を統合し、教育的なアウトプットを生成する。
        """
        pedagogical_explanation_parts = []
        ui_highlight_data = []  # UIでのハイライト情報などを格納

        overall_text_type = "Unknown"
        if len(context.sentences) == 1 and len(context.sentences[0].clauses) == 1:
            overall_text_type = "Simple Sentence"
        elif len(context.sentences) > 1:
            overall_text_type = "Multiple Sentences"
        # TODO: 重文、複文などの判定ロジックを追加

        for sent_idx, sentence in enumerate(context.sentences):
            pedagogical_explanation_parts.append(
                f"\n--- Sentence {sent_idx + 1}: {sentence.text} ---"
            )

            for clause_idx, clause in enumerate(sentence.clauses):
                clause_id = get_clause_id(sent_idx, clause_idx)  # 簡易的なID生成
                clause_interpretations = interpretations_by_clause.get(clause_id, [])
                fr_clause = fr_clauses_by_clause.get(
                    clause_id
                )  # FeatureRichClauseを取得

                if not clause_interpretations:
                    pedagogical_explanation_parts.append(
                        f'  Clause {clause_idx + 1} ("{clause.text}"): No clear interpretation found.'
                    )
                    continue

                # 最もスコアの高い解釈を選択
                best_interpretation = clause_interpretations[0]

                if best_interpretation.is_error:
                    pedagogical_explanation_parts.append(
                        f'  Clause {clause_idx + 1} ("{clause.text}"): '
                        f"**エラー検出！** {best_interpretation.error_description} "
                        f"(パターン: {best_interpretation.pattern_name}, スコア: {best_interpretation.score:.2f})"
                    )
                else:
                    explanation = self._generate_pattern_explanation(
                        best_interpretation, fr_clause, clause
                    )  # fr_clauseとclauseを渡す
                    pedagogical_explanation_parts.append(
                        f'  Clause {clause_idx + 1} ("{clause.text}"): {explanation}'
                    )
                    # UIハイライトデータの生成 (強化)
                    if fr_clause and fr_clause.main_verb:
                        # 主語
                        for subj in fr_clause.subject_candidates:
                            ui_highlight_data.append(
                                create_highlight_entry(subj, "#ADD8E6", "Subject")
                            )  # LightBlue
                        # 動詞
                        ui_highlight_data.append(
                            create_highlight_entry(
                                fr_clause.main_verb, "#90EE90", "Verb"
                            )
                        )  # LightGreen
                        # 目的語
                        for obj in fr_clause.object_candidates:
                            ui_highlight_data.append(
                                create_highlight_entry(obj, "#FFB6C1", "Object")
                            )  # LightPink
                        # 補語
                        for comp in fr_clause.complement_candidates:
                            ui_highlight_data.append(
                                create_highlight_entry(comp, "#DDA0DD", "Complement")
                            )  # Plum

                # 他の解釈も提示する場合
                if len(clause_interpretations) > 1:
                    pedagogical_explanation_parts.append("    (他の解釈候補: ")
                    for i, interp in enumerate(clause_interpretations[1:]):
                        pedagogical_explanation_parts.append(
                            f"      - {interp.pattern_name} (スコア: {interp.score:.2f})"
                        )
                        if i >= 2:  # 上位3つまで表示
                            break
                    pedagogical_explanation_parts.append("    )")

        pedagogical_explanation = "\n".join(pedagogical_explanation_parts)

        # 各分析セクションのテキストを生成
        word_level_analysis = self.report_generator.generate_word_level_analysis(
            context
        )
        phrase_clause_level_analysis = (
            self.report_generator.generate_phrase_clause_level_analysis(context)
        )
        sentence_level_analysis = (
            self.report_generator.generate_sentence_level_analysis(
                context, interpretations_by_clause
            )
        )
        verb_details = self.report_generator.generate_verb_details(fr_clauses_by_clause)
        modification_structure = self.report_generator.generate_modification_structure(
            context
        )
        semantic_roles = self.report_generator.generate_semantic_roles(
            fr_clauses_by_clause
        )

        return FinalAnalysisResult(
            context=context,
            interpretations_by_clause=interpretations_by_clause,
            overall_text_type=overall_text_type,
            pedagogical_explanation=pedagogical_explanation,
            ui_data={
                "highlights": ui_highlight_data,
                "word_level_analysis": word_level_analysis,
                "phrase_clause_level_analysis": phrase_clause_level_analysis,
                "sentence_level_analysis": sentence_level_analysis,
                "verb_details": verb_details,
                "modification_structure": modification_structure,
                "semantic_roles": semantic_roles,
            },
        )

    def _generate_pattern_explanation(
        self,
        interpretation: Interpretation,
        fr_clause: Optional[FeatureRichClause],
        clause: Clause,
    ) -> str:
        """
        パターンとFeatureRichClauseの情報に基づいて、教育的な解説を生成する。
        """
        explanation = f"この節は **{interpretation.pattern_name}** の構造を持つと解析されました。 (スコア: {interpretation.score:.2f})"

        # 文型に関する詳細
        if fr_clause:  # fr_clauseがNoneでないことを確認
            elements_str = []
            if fr_clause.subject_candidates:
                elements_str.append(
                    f"主語: {', '.join([t.text for t in fr_clause.subject_candidates])}"
                )
            if fr_clause.main_verb:
                elements_str.append(f"動詞: {fr_clause.main_verb.text}")
            if fr_clause.object_candidates:
                elements_str.append(
                    f"目的語: {', '.join([t.text for t in fr_clause.object_candidates])}"
                )
            if fr_clause.complement_candidates:
                elements_str.append(
                    f"補語: {', '.join([t.text for t in fr_clause.complement_candidates])}"
                )
            if elements_str:
                explanation += f"\n    主要要素: {'; '.join(elements_str)}."

        # 時制に関する詳細
        if (
            fr_clause and fr_clause.main_verb and fr_clause.morph_features
        ):  # fr_clauseがNoneでないことを確認
            morph_info = []
            if fr_clause.morph_features.get("Tense"):
                morph_info.append(f"時制: {fr_clause.morph_features['Tense']}")
            if fr_clause.morph_features.get("Aspect"):
                morph_info.append(f"相: {fr_clause.morph_features['Aspect']}")
            if fr_clause.morph_features.get("VerbForm"):
                morph_info.append(f"動詞の形: {fr_clause.morph_features['VerbForm']}")
            if fr_clause.morph_features.get("Voice"):
                morph_info.append(f"態: {fr_clause.morph_features['Voice']}")
            if morph_info:
                explanation += f"\n    動詞情報: {', '.join(morph_info)}."

        # 節タイプに関する詳細
        if clause.clause_type == "adverbial":
            explanation += "\n    この節は、主節の動詞を修飾する副詞節です。"
        elif clause.clause_type == "relative":
            explanation += "\n    この節は、直前の名詞を修飾する関係節です。"
        elif clause.clause_type == "main":
            explanation += "\n    この節は、文の主要な情報を含む主節です。"
        elif clause.clause_type == "coordinate":
            explanation += "\n    この節は、他の節と対等な関係にある等位節です。"

        return explanation


# テスト用の簡易的な実行
if __name__ == "__main__":
    import spacy
    from .text_decomposition import decompose_text
    from .feature_extraction import extract_features
    from .pattern_matching import PatternMatcher
    from .data_models import Context, Interpretation, FeatureRichClause

    test_nlp = spacy.load("en_core_web_sm")
    matcher = PatternMatcher()
    output_gen = OutputGenerator()

    test_text = "When I arrived at the station, she was reading a book that I had given her last week."
    context = decompose_text(test_text, test_nlp)

    all_interpretations_by_clause = {}
    all_fr_clauses_by_clause = {}

    for sent_idx, sentence in enumerate(context.sentences):
        for clause_idx, clause in enumerate(sentence.clauses):
            fr_clause = extract_features(clause)
            interpretations = matcher.evaluate_clause(fr_clause)
            clause_id = get_clause_id(sent_idx, clause_idx)
            all_interpretations_by_clause[clause_id] = interpretations
            all_fr_clauses_by_clause[clause_id] = fr_clause

    final_result = output_gen.generate_output(
        context, all_interpretations_by_clause, all_fr_clauses_by_clause
    )

    print("\n--- Final Pedagogical Explanation ---")
    print(final_result.pedagogical_explanation)
    print("\n--- UI Data (Highlights) ---")
    print(final_result.ui_data["highlights"])
