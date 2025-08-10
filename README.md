# SPAcy English Analyzer

SPAcy English Analyzerは、spaCyを利用して英文を詳細に解析し、その構造を可視化・解説するためのStreamlitアプリケーションです。文の分解、構文的特徴の抽出、パターンマッチングを通じて、教育的なフィードバックを生成することを目的としています。

## 主な機能

- **英文の自動分解**: 入力された英文を、文法的な意味を持つ「節」単位に自動で分解します。
- **構文的特徴の抽出**: 各節から、主動詞、主語、目的語、補語などの構文的な役割を抽出します。
- **パターンマッチング**: 定義された文法パターン（SVO, SVCなど）と照合し、文の構造を解釈します。
- **動的なUI表示**: 解析結果を、用途に応じた複数のUIサンプル（ボックス型、解説パネル型など）で表示します。
- **コードの分離**: 解析ロジックとUIロジックが分離されており、保守性と拡張性に優れています。

## アーキテクチャ概要

本プロジェクトは、以下の主要なモジュールで構成されています。

-   `src/spacy_english_analyzer/main.py`: Streamlitアプリケーションのエントリポイント。UIのページ選択ロジックを管理します。
-   `src/spacy_english_analyzer/ui_pages.py`: 各ページのUI描画ロジックを格納します。
-   `src/spacy_english_analyzer/data_models.py`: アプリケーション全体で使用されるデータ構造を定義します。
-   `src/spacy_english_analyzer/text_decomposition.py`: テキストを節に分解します。
-   `src/spacy_english_analyzer/feature_extraction.py`: 節から構文的特徴を抽出します。
-   `src/spacy_english_analyzer/pattern_matching.py`: パターンとのマッチングを行います。
-   `src/spacy_english_analyzer/output_generator.py`: 最終的な解説文とUIデータを生成します。

## セットアップ方法

1.  **リポジトリをクローンします（任意）:**
    ```bash
    git clone <repository_url>
    cd SPAcy_English_Analyzer
    ```

2.  **Python仮想環境を作成して有効化します:**
    -   Windowsの場合:
        ```bash
        python -m venv .venv
        .venv\Scripts\activate
        ```
    -   macOS / Linuxの場合:
        ```bash
        python -m venv .venv
        source .venv/bin/activate
        ```

3.  **必要なライブラリをインストールします:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **spaCyの言語モデルをダウンロードします:**
    ```bash
    python -m spacy download en_core_web_sm
    ```

## 実行方法

プロジェクトのルートディレクトリで以下のコマンドを実行すると、Streamlitアプリケーションが起動します。

```bash
streamlit run src/spacy_english_analyzer/main.py
```

## テストの実行方法

（現在、テストは整備中です）

```bash
pytest
```