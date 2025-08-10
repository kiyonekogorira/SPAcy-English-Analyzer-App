# 実装ステップ04: 第3層「マルチパターン評価＆スコアリングエンジン」の実装

本ドキュメントは、「スコアリングと文脈を核とする解析エンジン」のアーキテクチャにおける第3層の実装内容を記録する。

## 1. 目的

外部定義された文法パターン（正常パターンおよびエラーパターン）をロードし、`FeatureRichClause`オブジェクトに対してこれらのパターンを評価し、信頼度スコアに基づいて解釈をランキング付けするエンジンを構築する。

## 2. 実装ファイル

*   `patterns.yaml` (新規作成)
*   `src/spacy_english_analyzer/pattern_matching.py` (新規作成)

## 3. 実装内容

### 3.1. `patterns.yaml`の定義

プロジェクトのルートディレクトリに`patterns.yaml`ファイルを作成し、以下の初期パターンを定義した。

*   **正常パターン:** `SVOO`, `SVOC`, `SVO`, `SVC`, `SV`, `Passive_Voice`
*   **エラーパターン:** `SVA_Error_Mismatch` (主語と動詞の数の一致に関するエラー)

各パターンには、`pattern_name`, `type` (`Correct`または`Error`), `priority`, `elements` (マッチング条件), `scoring` (スコア計算ルール), `description` (エラーパターン用) を含めた。

### 3.2. `src/spacy_english_analyzer/pattern_matching.py`の実装

1.  **`PatternMatcher`クラス:**
    *   コンストラクタで`patterns.yaml`ファイルを読み込み、`Pattern`オブジェクトのリストとして保持する。パターンは`priority`の高い順にソートされる。

2.  **`_load_patterns`メソッド:**
    *   指定されたYAMLファイルからパターンデータをロードし、`Pattern`データクラスのインスタンスに変換する。

3.  **`evaluate_clause`メソッド:**
    *   `FeatureRichClause`オブジェクトを受け取り、ロードされた全ての`Pattern`に対して`_calculate_score`を呼び出す。
    *   スコアが0より大きい`Interpretation`オブジェクトのみをリストに追加し、最終的にスコアの高い順にソートして返す。

4.  **`_calculate_score`メソッド:**
    *   `FeatureRichClause`と`Pattern`を受け取り、その適合度を数値で返す。
    *   パターンの`elements`に定義された条件（`role`, `dep`, `morph_tag`, `lemma`）と`FeatureRichClause`の抽出された特徴を照合する。
    *   `scoring`セクションの`base_score`と`element_completeness_weight`を用いてスコアを計算する。
    *   `is_passive_flag`がパターンに設定されている場合、`FeatureRichClause`の`is_passive`属性との一致も確認する。
    *   パターンに適合しない場合はスコア`0`を返す。

5.  **テスト用の簡易実行ブロック:**
    *   `if __name__ == "__main__":`ブロック内に、複数のテスト英文を用いて`PatternMatcher`の動作を確認するコードを記述した。これにより、各英文に対する解釈のランキングとスコアが表示される。

## 4. 結果

`patterns.yaml`と`src/spacy_english_analyzer/pattern_matching.py`が作成され、新しいアーキテクチャの第3層である「マルチパターン評価＆スコアリングエンジン」の基本的な機能が実装された。これにより、`FeatureRichClause`から複数の文法解釈をスコア付きで抽出し、ランキング付けできるようになった。

---

**次のステップ:** 第4層「統合的・教育的アウトプット生成」の実装に着手する。
