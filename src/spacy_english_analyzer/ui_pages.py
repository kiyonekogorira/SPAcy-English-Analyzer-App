import streamlit as st
import os
from spacy_english_analyzer.data_models import FinalAnalysisResult


def load_html_file(file_path: str) -> str:
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        st.error(f"ファイルが見つかりません: {file_path}")
        return ""


def _create_analysis_box(title: str, content: str, preformatted: bool = False):
    """Helper function to create a styled box for analysis results."""
    content_html = f"<pre>{content}</pre>" if preformatted else content
    return f"""
    <div class='analysis-box'>
        <div class='analysis-header'>{title}</div>
        <div class='analysis-content'>{content_html}</div>
    </div>
    """


def display_native_box_view(result: FinalAnalysisResult, input_text: str):
    st.subheader("分析対象の英文")
    st.markdown(input_text)
    st.subheader("解析結果")
    # Custom CSS for box styling
    st.markdown(
        """
    <style>
    .analysis-box {
        background-color: #F8F9FA; /* Box Background */
        border-radius: 10px;
        padding: 15px;
        margin-bottom: 20px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
    }
    .analysis-header {
        color: #34495E; /* Header Text */
        border-bottom: 2px solid #5DADE2; /* Header Border */
        padding-bottom: 5px;
        margin-bottom: 10px;
        font-size: 1.1em;
    }
    .analysis-content {
        color: #2C3E50; /* Content Text */
    }
    </style>
    """
    )

    # Use the helper function to display the analysis boxes
    st.markdown(
        _create_analysis_box(
            "単語レベルの分析（品詞）",
            result.ui_data["word_level_analysis"],
            preformatted=True,
        ),
        unsafe_allow_html=True,
    )
    st.markdown(
        _create_analysis_box(
            "句・節レベルの分析",
            result.ui_data["phrase_clause_level_analysis"],
            preformatted=True,
        ),
        unsafe_allow_html=True,
    )
    st.markdown(
        _create_analysis_box("総合的な解説", result.pedagogical_explanation),
        unsafe_allow_html=True,
    )


def display_box_view(result: FinalAnalysisResult, input_text: str):
    # Load HTML template
    html_template = load_html_file(os.path.join("kiro", "Analysis_App_Box_Type.html"))

    # Replace static content with dynamic data
    # Find the start and end of the first <pre> block
    start_pre1 = html_template.find(
        "<h2>1. 単語レベルの分析（品詞）</h2>\n        <pre>"
    ) + len("<h2>1. 単語レベルの分析（品詞）</h2>\n        <pre>")
    end_pre1 = html_template.find("</pre>", start_pre1)
    old_word_analysis_pre_content = html_template[start_pre1:end_pre1].strip()

    # Find the start and end of the second <pre> block
    start_pre2 = html_template.find(
        "<h2>2. 句・節レベルの分析</h2>\n        <pre>"
    ) + len("<h2>2. 句・節レベルの分析</h2>\n        <pre>")
    end_pre2 = html_template.find("</pre>", start_pre2)
    old_phrase_clause_analysis_pre_content = html_template[start_pre2:end_pre2].strip()

    # Perform replacements
    # First, replace the content of the first <pre>
    modified_html = html_template.replace(
        old_word_analysis_pre_content, result.ui_data["word_level_analysis"]
    )
    # Then, replace the content of the second <pre> in the already modified HTML
    modified_html = modified_html.replace(
        old_phrase_clause_analysis_pre_content,
        result.ui_data["phrase_clause_level_analysis"],
    )

    st.html(modified_html)


def display_explanation_panel_view(result: FinalAnalysisResult, input_text: str):
    # Custom CSS for panel styling
    st.markdown(
        """
    <style>
    .explanation-panel-container {
        display: flex;
        flex-direction: row;
        gap: 20px;
        margin-top: 20px;
    }
    .main-content-panel {
        flex: 2; /* Takes 2/3 of the space */
        background-color: #FFFFFF;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
    }
    .explanation-panel {
        flex: 1; /* Takes 1/3 of the space */
        background-color: #E6F0F8; /* Light blue background */
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
    }
    .explanation-panel h3 {
        color: #34495E;
        border-bottom: 2px solid #5DADE2;
        padding-bottom: 5px;
        margin-bottom: 15px;
    }
    /* Highlight styling from main app */
    .highlight-subject { background-color: #ADD8E6; padding: 2px; border-radius: 3px; }
    .highlight-verb { background-color: #90EE90; padding: 2px; border-radius: 3px; }
    .highlight-object { background-color: #FFB6C1; padding: 2px; border-radius: 3px; }
    .highlight-complement { background-color: #DDA0DD; padding: 2px; border-radius: 3px; }
    </style>
    """,
        unsafe_allow_html=True,
    )

    # Create two columns for main content and explanation panel
    main_col, explanation_col = st.columns([2, 1])  # 2:1 ratio

    with main_col:
        st.subheader("分析対象の英文")
        # Apply highlights to the input text
        highlighted_html = input_text
        for highlight in sorted(
            result.ui_data["highlights"], key=lambda x: x["start_char"], reverse=True
        ):
            start = highlight["start_char"]
            end = highlight["end_char"]
            # color = highlight["color"] # F841: Local variable `color` is assigned to but never used
            role = highlight["role"]
            text_to_highlight = input_text[start:end]

            # Use specific classes for better styling control
            highlight_class = ""  # Default value
            if role == "Subject":
                highlight_class = "highlight-subject"
            elif role == "Verb":
                highlight_class = "highlight-verb"
            elif role == "Object":
                highlight_class = "highlight-object"
            elif role == "Complement":
                highlight_class = "highlight-complement"

            highlighted_html = (
                highlighted_html[:start]
                + f'<span class="{highlight_class}" title="{role}">{text_to_highlight}</span>'
                + highlighted_html[end:]
            )
        st.markdown(highlighted_html, unsafe_allow_html=True)

    with explanation_col:
        st.markdown(
            "<div class='explanation-panel'><h3>解析結果の解説</h3></div>",
            unsafe_allow_html=True,
        )
        st.markdown(result.pedagogical_explanation)


def display_static_html_page(page_title: str, html_file_path: str):
    st.title(page_title)
    html_content = load_html_file(html_file_path)
    st.html(html_content)


def display_main_app_view(result: FinalAnalysisResult, input_text: str):
    st.subheader("解析結果")
    st.markdown(result.pedagogical_explanation)

    st.markdown("---")
    st.subheader("UI描画データ (簡易ハイライト)")
    # ハイライト情報を表示（デバッグ用）
    st.json(result.ui_data["highlights"])

    st.markdown("---")
    st.subheader("元のテキストとハイライト")
    # 元のテキストにハイライトを適用して表示
    highlighted_html = input_text
    # ハイライトは逆順に適用しないと文字位置がずれる可能性がある
    for highlight in sorted(
        result.ui_data["highlights"], key=lambda x: x["start_char"], reverse=True
    ):
        start = highlight["start_char"]
        end = highlight["end_char"]
        # color = highlight["color"] # F841: Local variable `color` is assigned to but never used
        role = highlight["role"]
        text_to_highlight = input_text[start:end]  # input_textから切り出す

        # title属性を追加してマウスオーバーで役割を表示
        highlighted_html = (
            highlighted_html[:start]
            + f'<span style="background-color: {highlight["color"]}; padding: 2px; border-radius: 3px;" title="{role}">{text_to_highlight}</span>'
            + highlighted_html[end:]
        )
    st.markdown(highlighted_html, unsafe_allow_html=True)
