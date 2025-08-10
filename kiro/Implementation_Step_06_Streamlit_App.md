# 実装ステップ06: Streamlitアプリケーションの骨格構築と各層の統合

本ドキュメントは、これまでに実装した各層を統合し、Streamlitアプリケーションの骨格を構築した内容を記録する。

## 1. 目的

ユーザーからのテキスト入力を受け付け、第1層から第4層までの解析フローを実行し、最終的な解析結果をWebブラウザ上に表示するStreamlitアプリケーションを構築する。これにより、これまでの実装が実際に動作することを確認する。

## 2. 実装ファイル

`src/spacy_english_analyzer/main.py` (更新)

## 3. 実装内容

1.  **Streamlit UIの基本設定:**
    *   `st.set_page_config`を用いて、ページのレイアウト（`wide`）とタイトルを設定した。
    *   `st.title`と`st.markdown`でアプリケーションのタイトルと区切り線を表示した。

2.  **spaCyモデルのロードとキャッシュ:**
    *   `@st.cache_resource`デコレータを用いて`load_spacy_model`関数を定義し、`en_core_web_sm`モデルをロードするようにした。これにより、Streamlitアプリケーションの再実行時にモデルが何度もロードされるのを防ぎ、パフォーマンスを最適化した。

3.  **`PatternMatcher`と`OutputGenerator`のインスタンス化とセッション管理:**
    *   `st.session_state`を利用して、`PatternMatcher`と`OutputGenerator`のインスタンスをセッション間で保持するようにした。これにより、Streamlitの再実行サイクルにおいてこれらのオブジェクトが再初期化されるのを防ぎ、状態を維持できるようにした。

4.  **テキスト入力と解析実行ボタン:**
    *   `st.text_area`を用いてユーザーが英文を入力できるエリアを設置し、初期テキストを設定した。
    *   `st.button("解析する")`を配置し、ボタンがクリックされた際に解析処理が実行されるようにした。

5.  **解析フローの統合:**
    *   ボタンがクリックされ、入力テキストが存在する場合、以下の順序で各層の関数を呼び出した。
        *   **第1層:** `decompose_text(input_text)`
        *   **第2層:** `extract_features(clause)` (各節に対して実行)
        *   **第3層:** `st.session_state.pattern_matcher.evaluate_clause(fr_clause)` (各節に対して実行)
        *   **第4層:** `st.session_state.output_generator.generate_output(context, all_interpretations_by_clause)`

6.  **結果の表示:**
    *   `final_result.pedagogical_explanation`を`st.markdown`で表示し、解析結果の解説をユーザーに提示した。
    *   `final_result.ui_data["highlights"]`の内容を`st.json`で表示し、UI描画データのデバッグを可能にした。
    *   元のテキストに対して、`ui_data["highlights"]`の情報を用いて簡易的なハイライトを適用し、`st.markdown(..., unsafe_allow_html=True)`で表示した。ハイライト適用時の文字位置ずれを防ぐため、ハイライト情報を逆順にソートして適用する工夫を行った。

## 4. 結果

`src/spacy_english_analyzer/main.py`が更新され、これまでに実装した各層が統合されたStreamlitアプリケーションの骨格が構築された。これにより、ユーザーはWebブラウザを通じてテキストを入力し、解析結果を視覚的に確認できるようになった。

---

**次のステップ:** アプリケーションを起動し、動作確認を行う。
