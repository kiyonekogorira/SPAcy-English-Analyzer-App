import streamlit as st
import spacy
from typing import List, Dict, Callable

from spacy_english_analyzer.text_decomposition import decompose_text
from spacy_english_analyzer.feature_extraction import extract_features
from spacy_english_analyzer.pattern_matching import PatternMatcher
from spacy_english_analyzer.output_generator import OutputGenerator
from spacy_english_analyzer.data_models import (
    Interpretation,
    FeatureRichClause,
    FinalAnalysisResult,
)
from spacy_english_analyzer.tense_checker import check_tense_agreement
from spacy_english_analyzer.ui_pages import (
    display_main_app_view,
    display_native_box_view,
    display_box_view,
    display_explanation_panel_view,
    display_static_html_page,
)
from spacy_english_analyzer.utils import get_clause_id  # Import get_clause_id

import os


# spaCyモデルのロード (Streamlitのキャッシュ機能を使用)
@st.cache_resource
def load_spacy_model():
    return spacy.load("en_core_web_sm")


nlp = load_spacy_model()

# PatternMatcherとOutputGeneratorのインスタンス化
# Streamlitのセッションステートに保存することで、再実行時に再初期化されないようにする
if "pattern_matcher" not in st.session_state:
    st.session_state.pattern_matcher = PatternMatcher()
if "output_generator" not in st.session_state:
    st.session_state.output_generator = OutputGenerator()


def analyze_text(
    text: str, nlp, pattern_matcher, output_generator
) -> FinalAnalysisResult:
    context = decompose_text(text, nlp)
    all_interpretations_by_clause: Dict[int, List[Interpretation]] = {}
    all_fr_clauses_by_clause: Dict[int, FeatureRichClause] = {}
    for sent_idx, sentence in enumerate(context.sentences):
        for clause_idx, clause in enumerate(sentence.clauses):
            fr_clause = extract_features(clause)
            interpretations = pattern_matcher.evaluate_clause(fr_clause)
            clause_id = get_clause_id(
                sent_idx, clause_idx
            )  # Use get_clause_id directly
            all_interpretations_by_clause[clause_id] = interpretations
            all_fr_clauses_by_clause[clause_id] = fr_clause
    updated_interpretations_by_clause = check_tense_agreement(
        context, all_interpretations_by_clause, all_fr_clauses_by_clause
    )
    final_result = output_generator.generate_output(
        context, updated_interpretations_by_clause, all_fr_clauses_by_clause
    )
    return final_result


# --- Page rendering functions ---


def main_app_page():
    st.title("英文構造解析パートナー")
    st.markdown("---")
    input_text = st.text_area(
        "解析したい英文を入力してください：",
        "He said that he is happy.",
        height=150,
        key="main_input",
    )
    if st.button("解析する", key="main_analyze"):
        if input_text:
            result = analyze_text(
                input_text,
                nlp,
                st.session_state.pattern_matcher,
                st.session_state.output_generator,
            )
            display_main_app_view(result, input_text)
        else:
            st.warning("解析する英文を入力してください。")


def native_box_page():
    st.title("UIサンプル: Streamlitネイティブボックス型")
    input_text = st.text_area(
        "解析したい英文を入力してください：",
        "When I arrived at the station, she was reading a book that I had given her last week.",
        height=150,
        key="native_box_input",
    )
    if st.button("解析する", key="native_box_analyze"):
        if input_text:
            result = analyze_text(
                input_text,
                nlp,
                st.session_state.pattern_matcher,
                st.session_state.output_generator,
            )
            display_native_box_view(result, input_text)
        else:
            st.warning("解析する英文を入力してください。")


def box_page():
    st.title("UIサンプル: ボックス型")
    input_text = st.text_area(
        "解析したい英文を入力してください：",
        "When I arrived at the station, she was reading a book that I had given her last week.",
        height=150,
        key="box_input",
    )
    if input_text:
        result = analyze_text(
            input_text,
            nlp,
            st.session_state.pattern_matcher,
            st.session_state.output_generator,
        )
        display_box_view(result, input_text)
    else:
        st.warning("解析する英文を入力してください。")


def explanation_panel_page():
    st.title("UIサンプル: Streamlitネイティブ解説パネル型")
    input_text = st.text_area(
        "解析したい英文を入力してください：",
        "When I arrived at the station, she was reading a book that I had given her last week.",
        height=150,
        key="explanation_panel_input",
    )
    if st.button("解析する", key="explanation_panel_analyze"):
        if input_text:
            result = analyze_text(
                input_text,
                nlp,
                st.session_state.pattern_matcher,
                st.session_state.output_generator,
            )
            display_explanation_panel_view(result, input_text)
        else:
            st.warning("解析する英文を入力してください。")


# --- Main App ---

PAGES: Dict[str, Callable[[], None]] = {
    "英文解析アプリ": main_app_page,
    "UIサンプル: Streamlitネイティブボックス型": native_box_page,
    "UIサンプル: ボックス型": box_page,
    "UIサンプル: Streamlitネイティブ解説パネル型": explanation_panel_page,
    "UIサンプル: ツリー構造型": lambda: display_static_html_page(
        "UIサンプル: ツリー構造型", os.path.join("kiro", "Analysis_App_Tree_Type.html")
    ),
    "UIサンプル: 解説パネル型": lambda: display_static_html_page(
        "UIサンプル: 解説パネル型",
        os.path.join("kiro", "Analysis_App_Explanation_Panel_Type.html"),
    ),
    "UIサンプル: ステップ・バイ・ステップ型": lambda: display_static_html_page(
        "UIサンプル: ステップ・バイ・ステップ型",
        os.path.join("kiro", "Analysis_App_Step_by_Step_Type.html"),
    ),
    "UIサンプル: 表形式": lambda: display_static_html_page(
        "UIサンプル: 表形式", os.path.join("kiro", "Analysis_App_Table_Type.html")
    ),
}

st.set_page_config(layout="wide", page_title="英文構造解析パートナー")
st.sidebar.title("ナビゲーション")
page_selection = st.sidebar.radio(
    "表示するページを選択してください:", list(PAGES.keys())
)

# Render the selected page
page_func = PAGES[page_selection]
page_func()
