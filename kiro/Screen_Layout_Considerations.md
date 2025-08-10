### 画面レイアウト考察

本ドキュメントでは、アプリケーション全体の画面配置やUIパターン、およびデバイス（PC/スマートフォン）への適応性に関する考察を記述する。

---

#### 1. UI提案（初期）

##### UI提案1：【学習者主導型】インタラクティブ・アナライザーUI

*   **コンセプト:** 学習者が能動的に、知りたい情報の「深さ」と「種類」を自分でコントロールできるUI。情報の提示は受動的ではなく、ユーザーのアクションに反応して段階的に開示される。
*   **レイアウト案:**
    *   左側（入力エリア）: 大きなテキスト入力エリア、その下に「解析実行」ボタン。
    *   右側（解析結果エリア）: 初期表示は主要要素のハイライトのみ。単語ホバー/クリックで詳細情報ポップアップ。文型表示クリックで解説モーダル。深掘りタブ（句の構造、依存関係ツリー、文脈リンクなど）で詳細情報にアクセス。
*   **「対話的」である根拠:** 情報の段階的開示、学習ペースの尊重、能動的な探索。

##### UI提案2：【ガイド付き発見型】チャットボット風UI

*   **コンセプト:** 解析プロセスそのものを、AIアシスタントとの対話形式で見せていくUI。学習者はシステムからの質問に答える（あるいはボタンを押す）形で、段階的に文の構造を理解していく。
*   **レイアウト案:** 画面全体がチャットアプリのようなインターフェース。システムが質問を投げかけ、ユーザーが選択肢ボタンで応答するフロー。
*   **「対話的」である根拠:** 明確な質問と応答、思考の足場作り（スキャフォールディング）、ゲーミフィケーション要素。

##### UI提案3：【統合ダッシュボード型】マルチビュー連携UI

*   **コンセプト:** 「文の構造」「単語の意味」「文脈」といった異なる側面を、それぞれ独立しつつも相互に連携する複数のビュー（パネル）で同時に提示するUI。一つのビューでの操作が、他のビューの表示に影響を与える。
*   **レイアウト案:** 画面を3分割したダッシュボード。左上（構造ビュー）、右上（意味・語彙ビュー）、下部（文脈・談話ビュー）。
*   **「対話的」である根拠:** ビュー間の連動、多角的な分析、専門的なツール感。

---

#### 2. デバイス別のUI適性

| UIパターン | PCでの適性 | スマホでの適性 |
| :--- | :--- | :--- |
| **インタラクティブ・アナライザー** | ◎ | △（要最適化） |
| **チャットボット風** | 〇 | ◎ |
| **統合ダッシュボード型** | ◎（理想的） | ×（非推奨） |

**推奨されるアプローチ:**
*   **PCを主ターゲットとする場合:** 統合ダッシュボード型、またはインタラクティブ・アナライザー型。
*   **スマートフォンを主ターゲットとする場合:** チャットボット風UI、または最適化されたインタラクティブ・アナライザー型。
*   **両デバイスに対応する場合（クロスプラットフォーム）:** コアロジックは共通とし、UIはデバイスごとに最適化する。

---

#### 3. ワークシートレイアウトバリエーション

##### バリエーション1: 2カラム型シンプルワークシート

*   **特徴:** 最もオーソドックス。チェックと記入欄が並んでいて視線移動が少ない。汎用性が高く、紙でもデジタルでも使いやすい。A4横推奨。
*   **HTMLコード:**

```html
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<script src="https://cdn.tailwindcss.com"></script>
<title>英文解析ワークシートテンプレート</title>
<style>
body {
font-family: 'Noto Sans JP', sans-serif;
background-color: #F8F9FA;
color: #343A40;
line-height: 1.6;
padding: 20px;
}
.worksheet-container {
max-width: 1000px;
margin: 0 auto;
background-color: #FFFFFF;
border-radius: 12px;
box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
padding: 30px;
}
.worksheet-header {
text-align: center;
margin-bottom: 2rem;
}
.worksheet-header h1 {
font-size: 2.5rem;
font-weight: 700;
color: #34495E;
margin-bottom: 0.5rem;
}
.worksheet-header p {
color: #6C757D;
}
.analysis-section {
margin-bottom: 2rem;
border: 1px solid #E0E0E0;
border-radius: 8px;
overflow: hidden;
}
.analysis-section h2 {
font-size: 1.5rem;
font-weight: 700;
color: #FFFFFF;
background-color: #5DADE2; /* 青基調 */
padding: 12px 20px;
margin-top: 0;
}
.analysis-content {
display: flex;
flex-wrap: wrap;
}
.checkbox-col {
flex: 1;
padding: 20px;
border-right: 1px solid #E0E0E0;
}
.input-col {
flex: 1;
padding: 20px;
}
.checkbox-item {
margin-bottom: 10px;
}
.checkbox-item label {
display: flex;
align-items: center;
font-size: 1rem;
}
.checkbox-item input[type="checkbox"] {
margin-right: 10px;
width: 18px;
height: 18px;
}
.input-col textarea {
width: 100%;
min-height: 100px;
border: 1px solid #CED4DA;
border-radius: 4px;
padding: 10px;
font-size: 1rem;
font-family: 'Noto Sans JP', sans-serif;
}

/* レスポンシブ対応 */
@media (max-width: 768px) {
.analysis-content {
flex-direction: column;
}
.checkbox-col {
border-right: none;
border-bottom: 1px solid #E0E0E0;
}
}
</style>
</head>
<body>

<div class="worksheet-container">
<header class="worksheet-header">
<h1>英文解析ワークシート</h1>
<p>あらゆる英文を構造的・機能的に分解するためのテンプレートです。</p>
</header>

<div class="mb-6">
<h2 class="text-xl font-bold text-gray-800">分析対象の英文</h2>
<textarea class="w-full p-3 border border-gray-300 rounded-md" rows="3" placeholder="ここに英文を入力してください..."></textarea>
</div>

<!-- ステップ1: 品詞 -->
<div class="analysis-section">
<h2>ステップ1: 単語レベルの分析（品詞）</h2>
<div class="analysis-content">
<div class="checkbox-col">
<div class="checkbox-item"><label><input type="checkbox"> 名詞 (N)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 動詞 (V)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 形容詞 (Adj)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 副詞 (Adv)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 前置詞 (P)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 接続詞 (Conj)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> その他</label></div>
</div>
<div class="input-col">
<textarea placeholder="各単語の品詞を記入してください..."></textarea>
</div>
</div>
</div>

<!-- ステップ2: 句と節 -->
<div class="analysis-section">
<h2>ステップ2: 句と節の分析</h2>
<div class="analysis-content">
<div class="checkbox-col">
<p class="font-bold mb-2">句（Phrase）:</p>
<div class="checkbox-item"><label><input type="checkbox"> 名詞句 (NP)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 動詞句 (VP)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 形容詞句 (AdjP)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 副詞句 (AdvP)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 前置詞句 (PP)</label></div>
<p class="font-bold mt-4 mb-2">節（Clause）:</p>
<div class="checkbox-item"><label><input type="checkbox"> 独立節（Independent Clause）</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 従属節（Dependent Clause）</label></div>
<div class="ml-4">
<div class="checkbox-item"><label><input type="checkbox"> 名詞節</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 形容詞節（関係節）</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 副詞節</label></div>
</div>
</div>
<div class="input-col">
<textarea placeholder="句や節を特定し、その種類を記入してください..."></textarea>
</div>
</div>
</div>

<!-- 他のステップも同様に追加 -->

</div>

</body>
</html>
```

##### バリエーション2: 3段階分割型（チェック→補足→記入）

*   **特徴:** チェックだけでなく説明もすぐ確認できる。初心者向け。スペースが狭くなるので小さめフォント推奨。

##### バリエーション3: フォーム形式（スマホ向け縦長）

*   **特徴:** スマホの縦画面に最適。１つずつ順番にチェック・記入できる。印刷時は１ページ１項目ずつなど分割すると見やすい。

##### バリエーション4: 表形式で詳細分析も一目で見えるスタイル

*   **特徴:** 項目が一覧で網羅的に表示されるため、全体像を素早く把握したい場合に便利。項目数が多いと細かくなりすぎるため、まとめておくのがおすすめ。

---

#### 4. レイアウトバリエーションのHTMLサンプル

**レイアウト案1：2カラム型シンプルワークシート**

```html
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<script src="https://cdn.tailwindcss.com"></script>
<title>英文解析ワークシートテンプレート</title>
<style>
body {
font-family: 'Noto Sans JP', sans-serif;
background-color: #F8F9FA;
color: #343A40;
line-height: 1.6;
padding: 20px;
}
.worksheet-container {
max-width: 1000px;
margin: 0 auto;
background-color: #FFFFFF;
border-radius: 12px;
box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
padding: 30px;
}
.worksheet-header {
text-align: center;
margin-bottom: 2rem;
}
.worksheet-header h1 {
font-size: 2.5rem;
font-weight: 700;
color: #34495E;
margin-bottom: 0.5rem;
}
.worksheet-header p {
color: #6C757D;
}
.analysis-section {
margin-bottom: 2rem;
border: 1px solid #E0E0E0;
border-radius: 8px;
overflow: hidden;
}
.analysis-section h2 {
font-size: 1.5rem;
font-weight: 700;
color: #FFFFFF;
background-color: #5DADE2; /* 青基調 */
padding: 12px 20px;
margin-top: 0;
}
.analysis-content {
display: flex;
flex-wrap: wrap;
}
.checkbox-col {
flex: 1;
padding: 20px;
border-right: 1px solid #E0E0E0;
}
.input-col {
flex: 1;
padding: 20px;
}
.checkbox-item {
margin-bottom: 10px;
}
.checkbox-item label {
display: flex;
align-items: center;
font-size: 1rem;
}
.checkbox-item input[type="checkbox"] {
margin-right: 10px;
width: 18px;
height: 18px;
}
.input-col textarea {
width: 100%;
min-height: 100px;
border: 1px solid #CED4DA;
border-radius: 4px;
padding: 10px;
font-size: 1rem;
font-family: 'Noto Sans JP', sans-serif;
}

/* レスポンシブ対応 */
@media (max-width: 768px) {
.analysis-content {
flex-direction: column;
}
.checkbox-col {
border-right: none;
border-bottom: 1px solid #E0E0E0;
}
}
</style>
</head>
<body>

<div class="worksheet-container">
<header class="worksheet-header">
<h1>英文解析ワークシート</h1>
<p>あらゆる英文を構造的・機能的に分解するためのテンプレートです。</p>
</header>

<div class="mb-6">
<h2 class="text-xl font-bold text-gray-800">分析対象の英文</h2>
<textarea class="w-full p-3 border border-gray-300 rounded-md" rows="3" placeholder="ここに英文を入力してください..."></textarea>
</div>

<!-- ステップ1: 品詞 -->
<div class="analysis-section">
<h2>ステップ1: 単語レベルの分析（品詞）</h2>
<div class="analysis-content">
<div class="checkbox-col">
<div class="checkbox-item"><label><input type="checkbox"> 名詞 (N)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 動詞 (V)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 形容詞 (Adj)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 副詞 (Adv)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 前置詞 (P)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 接続詞 (Conj)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> その他</label></div>
</div>
<div class="input-col">
<textarea placeholder="各単語の品詞を記入してください..."></textarea>
</div>
</div>
</div>

<!-- ステップ2: 句と節 -->
<div class="analysis-section">
<h2>ステップ2: 句と節の分析</h2>
<div class="analysis-content">
<div class="checkbox-col">
<p class="font-bold mb-2">句（Phrase）:</p>
<div class="checkbox-item"><label><input type="checkbox"> 名詞句 (NP)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 動詞句 (VP)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 形容詞句 (AdjP)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 副詞句 (AdvP)</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 前置詞句 (PP)</label></div>
<p class="font-bold mt-4 mb-2">節（Clause）:</p>
<div class="checkbox-item"><label><input type="checkbox"> 独立節（Independent Clause）</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 従属節（Dependent Clause）</label></div>
<div class="ml-4">
<div class="checkbox-item"><label><input type="checkbox"> 名詞節</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 形容詞節（関係節）</label></div>
<div class="checkbox-item"><label><input type="checkbox"> 副詞節</label></div>
</div>
</div>
<div class="input-col">
<textarea placeholder="句や節を特定し、その種類を記入してください..."></textarea>
</div>
</div>
</div>

<!-- 他のステップも同様に追加 -->

</div>

</body>
</html>
```

**レイアウト案2：3段階分割型（チェック→補足→記入）**

```html
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<script src="https://cdn.tailwindcss.com"></script>
<title>英文解析 3段階分割型サンプル</title>
<style>
body {
font-family: 'Noto Sans JP', sans-serif;
background-color: #F8F9FA;
color: #343A40;
line-height: 1.6;
padding: 20px;
}
.container {
max-width: 800px;
margin: 0 auto;
background-color: #FFFFFF;
border-radius: 12px;
box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
padding: 30px;
}
h1 {
font-size: 2rem;
color: #34495E;
text-align: center;
margin-bottom: 1.5rem;
}
.sample-sentence {
font-size: 1.1rem;
font-weight: 600;
padding: 15px;
background-color: #E6F0F8;
border-left: 5px solid #5DADE2;
border-radius: 6px;
margin-bottom: 2rem;
}
.analysis-section {
margin-bottom: 2rem;
border: 1px solid #E0E0E0;
border-radius: 8px;
overflow: hidden;
}
.analysis-section h2 {
font-size: 1.4rem;
font-weight: 700;
color: #FFFFFF;
background-color: #5DADE2; /* 青基調 */
padding: 12px 20px;
margin-top: 0;
}
.analysis-content {
display: flex;
flex-direction: column;
}
.row {
display: flex;
border-bottom: 1px solid #E0E0E0;
}
.row:last-child {
border-bottom: none;
}
.col {
padding: 15px;
}
.col-check {
flex: 0 0 100px; /* 固定幅 */
border-right: 1px solid #E0E0E0;
background-color: #F5F5F5;
}
.col-desc {
flex: 1;
border-right: 1px solid #E0E0E0;
}
.col-input {
flex: 1;
}
.col-input textarea {
width: 100%;
min-height: 50px;
border: none;
padding: 5px;
font-size: 0.95rem;
font-family: 'Noto Sans JP', sans-serif;
}
</style>
</head>
<body>

<div class="container">
<h1>英文解析 3段階分割型サンプル</h1>

<div class="sample-sentence">
When I arrived at the station, she was reading a book that I had given her last week.
</div>

<div class="analysis-section">
<h2>ステップ1: 単語レベルの分析（品詞）</h2>
<div class="analysis-content">
<div class="row">
<div class="col col-check"><input type="checkbox"> 名詞</div>
<div class="col col-desc">人や物を表す言葉です。</div>
<div class="col col-input"><textarea placeholder="例: station, book"></textarea></div>
</div>
<div class="row">
<div class="col col-check"><input type="checkbox"> 動詞</div>
<div class="col col-desc">動作や状態を表す言葉です。</div>
<div class="col col-input"><textarea placeholder="例: arrived, reading"></textarea></div>
</div>
<!-- 他の品詞も同様に追加 -->
</div>
</div>

</div>

</body>
</html>
```

**レイアウト案3：フォーム形式（スマホ向け縦長）**

```html
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<script src="https://cdn.tailwindcss.com"></script>
<title>英文解析 フォーム形式サンプル</title>
<style>
body {
font-family: 'Noto Sans JP', sans-serif;
background-color: #F8F9FA;
color: #343A40;
line-height: 1.6;
padding: 20px;
}
.container {
max-width: 600px;
margin: 0 auto;
background-color: #FFFFFF;
border-radius: 12px;
box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
padding: 30px;
}
h1 {
font-size: 2rem;
color: #34495E;
text-align: center;
margin-bottom: 1.5rem;
}
.sample-sentence {
font-size: 1.1rem;
font-weight: 600;
padding: 15px;
background-color: #E6F0F8;
border-left: 5px solid #5DADE2;
border-radius: 6px;
margin-bottom: 2rem;
}
.analysis-section {
margin-bottom: 2rem;
border: 1px solid #E0E0E0;
border-radius: 8px;
padding: 20px;
}
.analysis-section h2 {
font-size: 1.4rem;
font-weight: 700;
color: #34495E;
border-bottom: 2px solid #5DADE2;
padding-bottom: 8px;
margin-bottom: 1rem;
}
.form-group {
margin-bottom: 1.5rem;
}
.form-group label {
display: block;
font-weight: bold;
margin-bottom: 8px;
}
.form-group input[type="checkbox"] {
margin-right: 8px;
}
.form-group textarea {
width: 100%;
min-height: 80px;
border: 1px solid #CED4DA;
border-radius: 4px;
padding: 10px;
font-size: 1rem;
font-family: 'Noto Sans JP', sans-serif;
}
</style>
</head>
<body>

<div class="container">
<h1>英文解析 フォーム形式サンプル</h1>

<div class="sample-sentence">
When I arrived at the station, she was reading a book that I had given her last week.
</div>

<div class="analysis-section">
<h2>ステップ1: 単語レベルの分析（品詞）</h2>
<div class="form-group">
<label>名詞:</label>
<textarea placeholder="文中の名詞を記入してください..."></textarea>
</div>
<div class="form-group">
<label>動詞:</label>
<textarea placeholder="文中の動詞を記入してください..."></textarea>
</div>
<!-- 他の品詞も同様に追加 -->
</div>

<div class="analysis-section">
<h2>ステップ2: 句と節の分析</h2>
<div class="form-group">
<label>句の種類:</label>
<div>
<input type="checkbox" id="np"><label for="np">名詞句</label><br>
<input type="checkbox" id="vp"><label for="vp">動詞句</label><br>
</div>
<textarea placeholder="句を特定し、その種類を記入してください..."></textarea>
</div>
<!-- 他の句・節も同様に追加 -->
</div>

</div>

</body>
</html>
```

**レイアウト案4：表形式で詳細分析も一目で見えるスタイル**

```html
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<script src="https://cdn.tailwindcss.com"></script>
<title>英文解析 表形式サンプル</title>
<style>
body {
font-family: 'Noto Sans JP', sans-serif;
background-color: #F8F9FA;
color: #343A40;
line-height: 1.6;
padding: 20px;
}
.container {
max-width: 900px;
margin: 0 auto;
background-color: #FFFFFF;
border-radius: 12px;
box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
padding: 30px;
}
h1 {
font-size: 2rem;
color: #34495E;
text-align: center;
margin-bottom: 1.5rem;
}
.sample-sentence {
font-size: 1.1rem;
font-weight: 600;
padding: 15px;
background-color: #E6F0F8;
border-left: 5px solid #5DADE2;
border-radius: 6px;
margin-bottom: 2rem;
}
table {
width: 100%;
border-collapse: collapse;
margin-bottom: 2rem;
}
th, td {
border: 1px solid #CED4DA;
padding: 12px;
text-align: left;
}
th {
background-color: #E6F0F8;
color: #34495E;
font-weight: bold;
}
tr:nth-child(even) {
background-color: #F5F5F5;
}
textarea {
width: 100%;
min-height: 50px;
border: none;
padding: 5px;
font-size: 0.95rem;
font-family: 'Noto Sans JP', sans-serif;
resize: vertical;
}
</style>
</head>
<body>

<div class="container">
<h1>英文解析 表形式サンプル</h1>

<div class="sample-sentence">
When I arrived at the station, she was reading a book that I had given her last week.
</div>

<table>
<thead>
<tr>
<th>項目</th>
<th>チェック (✔)</th>
<th>詳細例・説明</th>
<th>記入欄</th>
</tr>
</thead>
<tbody>
<tr>
<td>品詞</td>
<td><input type="checkbox"> 名詞</td>
<td>人や物を表す名詞</td>
<td><textarea placeholder="例: station, book"></textarea></td>
</tr>
<tr>
<td></td>
<td><input type="checkbox"> 動詞</td>
<td>動作や状態を表す動詞</td>
<td><textarea placeholder="例: arrived, reading"></textarea></td>
</tr>
<tr>
<td>句・節</td>
<td><input type="checkbox"> 名詞句</td>
<td>主語や目的語になる句</td>
<td><textarea placeholder="例: a book"></textarea></td>
</tr>
<tr>
<td></td>
<td><input type="checkbox"> 副詞節</td>
<td>時間や場所を表す節</td>
<td><textarea placeholder="例: When I arrived at the station"></textarea></td>
</tr>
<tr>
<td>文型</td>
<td><input type="checkbox"> 第1文型 (S+V)</td>
<td>主語と動詞のみ</td>
<td><textarea placeholder="例: I arrived"></textarea></td>
</tr>
<tr>
<td></td>
<td><input type="checkbox"> 第3文型 (S+V+O)</td>
<td>主語、動詞、目的語</td>
<td><textarea placeholder="例: she was reading a book"></textarea></td>
</tr>
<!-- 他の項目も同様に追加 -->
</tbody>
</table>

</div>

</body>
</html>
```

#### 4. ページ全体の構成イメージ

英文解析テンプレートを使った網羅的な分析結果をまとめるページとして、以下の構成を提案します。

*   **ヘッダー**: ページタイトル、簡単な説明文。
*   **例文表示**: 分析対象の英文を見やすく大きめのフォントで表示（色分けなどがあればここでも簡単に示す）。
*   **分析セクション**: 6つの大きな分析パートに分ける（見出し付きで区切る）。
    *   単語レベルの分析（品詞）
    *   句・節レベルの分析
    *   文全体の分析
    *   動詞の詳細
    *   修飾構造
    *   意味的役割
*   **フッター**: ページ作成者や参考文献、連絡先など。

**レイアウトイメージ**

```
----------------------------------------------------
| ヘッダー：タイトル＋説明文                       |
----------------------------------------------------
| 例文（大きめフォント・色分け）                   |
----------------------------------------------------
| 1. 単語レベルの分析                              |
|   ・品詞色分け例文                               |
|   ・簡単な解説                                   |
----------------------------------------------------
| 2. 句・節レベルの分析                            |
|   ・区分の説明＋例                               |
----------------------------------------------------
| 3. 文全体の分析                                  |
|   ・文型、機能、構造の説明                       |
----------------------------------------------------
| 4. 動詞の詳細                                    |
|   ・時制、相、法、態の解説                       |
----------------------------------------------------
| 5. 修飾構造                                      |
|   ・前置修飾、後置修飾の解説                     |
----------------------------------------------------
| 6. 意味的役割                                    |
|   ・各要素の意味役割の説明                       |
----------------------------------------------------
| フッター：作成者、参考、連絡先                   |
----------------------------------------------------
```

#### 5. 色分けのコンセプト

小中学生向けで、目に優しく理解しやすい色の配色パターンを提案します。背景は真っ白を避けて、柔らかい淡い色やアイボリー系にすると良いでしょう。

**小中学生向けのやさしい色分けパターン例（背景は明るいパステル系）**

| 分類役割       | 色のイメージ           | カラーコード例       | 説明                                     |
| :------------- | :--------------------- | :------------------- | :--------------------------------------- |
| 動詞・助動詞   | やさしいレッド系（ピンク寄り） | `#D9534F`（サーモンレッド） | 赤系でも優しい印象で強調はできるが、きつくない |
| 名詞・代名詞   | やわらかいブルー系     | `#5DADE2`（ライトブルー） | クールで落ち着き、読みやすい             |
| 形容詞・副詞   | やさしいグリーン系     | `#82E0AA`（ミントグリーン） | 柔らかい緑で癒し効果も                   |
| 前置詞・接続詞 | ライトグレー系         | `#B2BABB`（ソフトグレー） | 控えめで目に優しい                       |
| 冠詞・助詞的役割 | ベージュ系や淡いグレー | `#F5DEB3`（ウィート） | 柔らかい暖色で文字と馴染む               |

**背景色例**

*   淡いクリーム色やライトベージュ (`#FFF8DC`, `#FAF0E6`)
*   淡いパステルブルー (`#E6F0FA`)
*   淡いパステルグリーン (`#E8F8F5`)

**ポイント**

*   色数は多くなりすぎず5〜6色程度に絞ると見やすいです。
*   色は彩度を抑え、目に優しいトーンにするのがおすすめです。


