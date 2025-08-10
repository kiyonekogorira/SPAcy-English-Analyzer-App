# 実装ステップ03: 第2層「深層特徴抽出」の実装

本ドキュメントは、「スコアリングと文脈を核とする解析エンジン」のアーキテクチャにおける第2層の実装内容を記録する。

## 1. 目的

第1層で分解された`Clause`オブジェクトから、文型判定や意味解析に必要な主要な文法要素、形態素情報、その他の特徴を網羅的に抽出し、`FeatureRichClause`オブジェクトを生成する。

## 2. 実装ファイル

`src/spacy_english_analyzer/feature_extraction.py`

## 3. 実装内容

1.  **`extract_features`関数の定義:**
    *   `Clause`オブジェクトを受け取り、`FeatureRichClause`オブジェクトを返すメイン関数として定義した。

2.  **主要な文法要素の特定:**
    *   `Clause`内の各トークンをループし、spaCyの依存関係ラベル（`token.dep_`）と品詞（`token.pos_`）に基づいて、以下の要素候補をリストアップした。
        *   `main_verb`: 句の主動詞（`ROOT`依存関係を持つ動詞を優先し、見つからない場合は句内の最初の動詞をフォールバック）。
        *   `subject_candidates`: 主語候補（`nsubj`, `nsubjpass`, `csubj`, `expl`）。
        *   `object_candidates`: 目的語候補（`dobj`, `iobj`）。
        *   `complement_candidates`: 補語候補（`acomp`, `xcomp`, `attr`, `oprd`）。

3.  **形態素情報の抽出:**
    *   `main_verb`から`token.morph.to_dict()`を用いて形態素情報（時制、法、態など）を抽出し、`morph_features`に格納した。

4.  **受動態の判定:**
    *   `main_verb`の子に`auxpass`依存関係を持つ助動詞が存在するかどうかで、受動態であるかを判定し、`is_passive`フラグを設定した。

5.  **テスト用の簡易実行ブロック:**
    *   `if __name__ == "__main__":`ブロック内に、`SVO`, `SVC`, 受動態, 命令文などのテストケースを記述し、`extract_features`関数の動作を確認できるようにした。

## 4. 結果

`src/spacy_english_analyzer/feature_extraction.py`が作成され、新しいアーキテクチャの第2層である「深層特徴抽出」の基本的な機能が実装された。これにより、`Clause`オブジェクトから文型判定に必要な詳細な特徴を抽出できるようになった。

---

**次のステップ:** 第3層「マルチパターン評価＆スコアリングエンジン」の実装に着手する。
