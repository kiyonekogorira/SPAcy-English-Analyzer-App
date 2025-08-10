# 実装ステップ07: 第1層「テキスト分解エンジン」の節分割ロジック強化

本ドキュメントは、複雑な英文の解析を可能にするため、第1層「テキスト分解エンジン」の節分割ロジックを強化した内容を記録する。

## 1. 目的

例文「`When I arrived at the station, she was reading a book that I had given her last week.`」のような複雑な文を、正確に主節、副詞節、関係節に分割し、それぞれのタイプを判定できるようにする。

## 2. 実装ファイル

`src/spacy_english_analyzer/text_decomposition.py` (更新)

## 3. 実装内容

1.  **`find_clauses_in_sentence`関数の新設:**
    *   `decompose_text`関数から節抽出ロジックを分離し、`find_clauses_in_sentence(spacy_sent: Span)`として独立させた。
    *   この関数はspaCyの文オブジェクトを受け取り、`Clause`オブジェクトのリストを返す。

2.  **節の開始点特定ロジックの強化:**
    *   文の開始点（インデックス0）を常に節の開始点候補とする。
    *   以下の条件に基づいて、より正確な節の開始点（`clause_starts`）を特定するようにした。
        *   **接続詞・関係詞:** `token.dep_`が`"mark"`（従属接続詞）や`"relcl"`（関係節のルート）、`token.pos_`が`"SCONJ"`（従属接続詞）であるトークンを節の開始点候補とする。
        *   **関係代名詞の`that`など:** `token.pos_ == "PRON"`かつ`token.dep_ == "nsubj"`で、その`head`が動詞であり、かつその動詞の前に句読点がある場合（簡易的な関係節の開始点検出）。
        *   **句読点による区切り:** コンマの後に動詞や主語が続く場合を新しい節の開始点とみなす簡易ロジックを追加。

3.  **節のタイプ判定（簡易版）:**
    *   抽出された各節に対して、以下の簡易的なルールで`clause_type`を判定するロジックを追加した。
        *   文の最初の節は`"main"`（主節）の可能性が高い。
        *   節の最初のトークンの`dep_`が`"mark"`または`pos_`が`"SCONJ"`であれば`"adverbial"`（副詞節）。
        *   節の最初のトークンが関係節の条件を満たせば`"relative"`（関係節）。

4.  **`decompose_text`関数の変更:**
    *   `find_clauses_in_sentence`関数を呼び出すように変更し、`nlp_model`引数を`find_clauses_in_sentence`には渡さないようにした（`find_clauses_in_sentence`は`spacy_sent`オブジェクトを直接操作するため`nlp_model`は不要）。

5.  **テスト用の簡易実行ブロックの更新:**
    *   `if __name__ == "__main__":`ブロックに、目標例文「`When I arrived at the station, she was reading a book that I had given her last week.`」を追加し、強化された節分割ロジックの動作を確認できるようにした。

## 4. 結果

`src/spacy_english_analyzer/text_decomposition.py`が更新され、新しいアーキテクチャの第1層である「テキスト分解エンジン」の節分割ロジックが強化された。これにより、複雑な文から主節、副詞節、関係節をより正確に抽出し、タイプを判定できるようになった。

---

**次のステップ:** 第2層「深層特徴抽出」の形態素情報抽出を強化する。
