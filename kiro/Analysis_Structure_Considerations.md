### 解析構造考察

本ドキュメントでは、英文解析の結果をどのように構造化し、学習者に提示するかに関するアプローチを考察する。特に、文の構造や要素間の関係性を視覚的に表現する方法、および日本語解説の統合パターンに焦点を当てる。

---

#### 1. 英文解析結果の理解を深めるアプローチ

機能追加よりも、英文解析の結果をより理解しやすくすることに集中する。

*   **ハイライト表示:** 分析対象の英文で、品詞や文法要素ごとに色分けし、どこがどの役割を担っているかを一目でわかるようにする。
*   **要素間のつながりの可視化:** 解析結果をただの箇条書きにするのではなく、どの要素がどの要素を修飾しているかを矢印や線のデザインで表現する。これにより、文の構造を「見る」ことができる。

**HTMLコード（構造可視化デザイン）:**

```html
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>英文解析アプリ（構造可視化デザイン）</title>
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
}
.analysis-section h2 {
font-size: 1.4rem;
font-weight: 700;
color: #34495E;
border-bottom: 2px solid #5DADE2;
padding-bottom: 8px;
margin-bottom: 1rem;
}
.analysis-item {
margin-bottom: 1rem;
}
.analysis-item strong {
color: #5DADE2;
}
.analysis-item .explanation {
margin-left: 20px;
color: #6C757D;
}
.arrow-visual {
margin-top: 1rem;
background-color: #f0f4f8;
border-radius: 8px;
padding: 15px;
}
.arrow-visual p {
margin: 0.5rem 0;
}
.arrow-visual .source {
color: #D9534F; /* 赤系 */
font-weight: bold;
}
.arrow-visual .target {
color: #5DADE2; /* 青系 */
font-weight: bold;
}
.arrow-visual .relation {
color: #28A745; /* 緑系 */
font-weight: bold;
}

/* 色分けクラス */
.verb { color: #D9534F; font-weight: bold; }
.noun, .pronoun { color: #5DADE2; font-weight: bold; }
.adjadv { color: #82E0AA; font-weight: bold; }
.prepconj, .relative { color: #B2BABB; font-weight: bold; }
.article { color: #F5DEB3; font-weight: bold; }
</style>
</head>
<body>

<div class="container">
<h1>英文解析アプリ（構造可視化デザイン）</h1>

<div class="sample-sentence">
<span class="prepconj">When</span> <span class="pronoun">I</span> <span class="verb">arrived</span> <span class="prepconj">at</span> <span class="article">the</span> <span class="noun">station</span><span class="comma">,</span>
<span class="pronoun">she</span> <span class="verb">was</span> <span class="verb">reading</span> <span class="article">a</span> <span class="noun">book</span> <span class="relative">that</span> <span class="pronoun">I</span> <span class="verb">had</span> <span class="verb">given</span> <span class="pronoun">her</span> <span class="adjadv">last</span> <span class="noun">week</span><span class="comma">.</span>
</div>

<div class="analysis-section">
<h2>文の構造と関係性</h2>
<div class="arrow-visual">
<p><span class="source">When I arrived at the station</span> <span class="relation">→ 修飾 →</span> <span class="target">she was reading</span> (副詞節が主節の動詞を修飾)</p>
<p><span class="source">that I had given her last week</span> <span class="relation">→ 修飾 →</span> <span class="target">a book</span> (関係節が名詞を修飾)</p>
<p><span class="source">she</span> <span class="relation">→ 主語 →</span> <span class="target">was reading</span></p>
<p><span class="source">was reading</span> <span class="relation">→ 動詞 →</span> <span class="target">a book</span></p>
</div>
</div>

<div class="analysis-section">
<h2>詳細分析</h2>
<div class="analysis-item">
<strong>品詞レベルの分析:</strong>
<p class="explanation">各単語がどの品詞に属するかを色分けで示しています。</p>
</div>
<div class="analysis-item">
<strong>句・節レベルの分析:</strong>
<p class="explanation">文が「When I arrived at the station」(副詞節) と「she was reading a book that I had given her last week」(主節) に分かれます。</p>
</div>
<div class="analysis-item">
<strong>文型:</strong>
<p class="explanation">副詞節は第1文型(S+V)、主節は第3文型(S+V+O)、関係節は第4文型(S+V+O+O)です。</p>
</div>
<div class="analysis-item">
<strong>動詞の詳細:</strong>
<p class="explanation">arrived (過去形), was reading (過去進行形), had given (過去完了形) と、異なる時制が使われています。</p>
</div>
</div>

</div>

</body>
</html>
```

---

#### 2. 文の構造を階層やインタラクティブな要素で可視化

##### バリエーション1: ツリー構造型

文全体を木の枝のように階層的に表示する。文の幹となる「主節」から枝分かれするように「副詞節」や「関係節」がぶら下がり、それぞれの役割を視覚的に把握するのに役立つ。

**HTMLコード:**

```html
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>英文解析アプリ（ツリー構造型）</title>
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
.tree-view {
background-color: #f0f4f8;
border-radius: 8px;
padding: 20px;
}
.node {
margin-left: 20px;
position: relative;
padding-left: 15px;
}
.node::before {
content: '';
position: absolute;
left: 0;
top: 0.8em;
width: 10px;
height: 2px;
background-color: #5DADE2;
}
.node::after {
content: '';
position: absolute;
left: 0;
top: 0;
width: 2px;
height: 100%;
background-color: #5DADE2;
}
.node:last-child::after {
height: 0.8em; /* 最後の要素は下線を短く */
}
.node-label {
font-weight: bold;
color: #34495E;
}
.node-content {
background-color: #FFFFFF;
border: 1px solid #D9E2EC;
border-radius: 5px;
padding: 8px 12px;
margin: 5px 0;
font-size: 0.95rem;
color: #495057;
}

/* 色分けクラス */
.verb { color: #D9534F; font-weight: bold; }
.noun, .pronoun { color: #5DADE2; font-weight: bold; }
.adjadv { color: #82E0AA; font-weight: bold; }
.prepconj, .relative { color: #B2BABB; font-weight: bold; }
.article { color: #F5DEB3; font-weight: bold; }
</style>
</head>
<body>

<div class="container">
<h1>英文解析アプリ（ツリー構造型）</h1>

<div class="sample-sentence">
<span class="prepconj">When</span> <span class="pronoun">I</span> <span class="verb">arrived</span> <span class="prepconj">at</span> <span class="article">the</span> <span class="noun">station</span><span class="comma">,</span>
<span class="pronoun">she</span> <span class="verb">was</span> <span class="verb">reading</span> <span class="article">a</span> <span class="noun">book</span> <span class="relative">that</span> <span class="pronoun">I</span> <span class="verb">had</span> <span class="verb">given</span> <span class="pronoun">her</span> <span class="adjadv">last</span> <span class="noun">week</span><span class="comma">.</span>
</div>

<div class="analysis-section">
<h2>文のツリー構造</h2>
<div class="tree-view">
<div class="node">
<div class="node-label">文全体 (複文)</div>
<div class="node-content">
<span class="prepconj">When</span> <span class="pronoun">I</span> <span class="verb">arrived</span> <span class="prepconj">at</span> <span class="article">the</span> <span class="noun">station</span><span class="comma">,</span>
<span class="pronoun">she</span> <span class="verb">was</span> <span class="verb">reading</span> <span class="article">a</span> <span class="noun">book</span> <span class="relative">that</span> <span class="pronoun">I</span> <span class="verb">had</span> <span class="verb">given</span> <span class="pronoun">her</span> <span class="adjadv">last</span> <span class="noun">week</span><span class="comma">.</span>
</div>
<div class="node">
<div class="node-label">├─ 主節 (Independent Clause)</div>
<div class="node-content">
<span class="pronoun">she</span> <span class="verb">was</span> <span class="verb">reading</span> <span class="article">a</span> <span class="noun">book</span> <span class="relative">that</span> <span class="pronoun">I</span> <span class="verb">had</span> <span class="verb">given</span> <span class="pronoun">her</span> <span class="adjadv">last</span> <span class="noun">week</span><span class="comma">.</span>
</div>
<div class="node">
<div class="node-label">│  ├─ 関係節 (Relative Clause)</div>
<div class="node-content">
<span class="relative">that</span> <span class="pronoun">I</span> <span class="verb">had</span> <span class="verb">given</span> <span class="pronoun">her</span> <span class="adjadv">last</span> <span class="noun">week</span><span class="comma">.</span>
</div>
</div>
</div>
<div class="node">
<div class="node-label">├─ 副詞節 (Adverbial Clause)</div>
<div class="node-content">
<span class="prepconj">When</span> <span class="pronoun">I</span> <span class="verb">arrived</span> <span class="prepconj">at</span> <span class="article">the</span> <span class="noun">station</span><span class="comma">.</span>
</div>
</div>
</div>
</div>

</div>

</body>
</html>
```

##### バリエーション2: フローティングカード型

文を構成する主要な要素（主語、動詞、目的語など）を個別のカードとして表示する。カード間のつながりを視覚化することで、文法要素がどのように組み合わされているかを直感的に理解できる。

**HTMLコード:**

```html
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>英文解析アプリ（フローティングカード型）</title>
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
.card-container {
display: flex;
flex-wrap: wrap;
justify-content: center;
gap: 20px;
padding: 20px;
background-color: #f0f4f8;
border-radius: 8px;
}
.card {
background-color: #FFFFFF;
border: 1px solid #D9E2EC;
border-radius: 8px;
box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
padding: 15px;
width: 200px;
text-align: center;
position: relative;
}
.card-title {
font-weight: bold;
font-size: 1.1rem;
margin-bottom: 5px;
color: #34495E;
}
.card-content {
font-size: 0.95rem;
color: #495057;
}
.card.verb-card .card-title { color: #D9534F; }
.card.noun-card .card-title { color: #5DADE2; }
.card.adjadv-card .card-title { color: #82E0AA; }
.card.prepconj-card .card-title { color: #B2BABB; }

/* 簡易的な接続線（CSSのみでは複雑な関係性は難しい） */
.connection-line {
position: absolute;
background-color: #6C757D;
height: 2px;
}
</style>
</head>
<body>

<div class="container">
<h1>英文解析アプリ（フローティングカード型）</h1>

<div class="sample-sentence">
<span class="prepconj">When</span> <span class="pronoun">I</span> <span class="verb">arrived</span> <span class="prepconj">at</span> <span class="article">the</span> <span class="noun">station</span><span class="comma">,</span>
<span class="pronoun">she</span> <span class="verb">was</span> <span class="verb">reading</span> <span class="article">a</span> <span class="noun">book</span> <span class="relative">that</span> <span class="pronoun">I</span> <span class="verb">had</span> <span class="verb">given</span> <span class="pronoun">her</span> <span class="adjadv">last</span> <span class="noun">week</span><span class="comma">.</span>
</div>

<div class="analysis-section">
<h2>文の要素カード</h2>
<div class="card-container">
<div class="card noun-card">
<div class="card-title">主語</div>
<div class="card-content">I, she</div>
</div>
<div class="card verb-card">
<div class="card-title">動詞</div>
<div class="card-content">arrived, was reading, had given</div>
</div>
<div class="card noun-card">
<div class="card-title">目的語</div>
<div class="card-content">a book, her</div>
</div>
<div class="card prepconj-card">
<div class="card-title">接続詞</div>
<div class="card-content">When, that</div>
</div>
<div class="card adjadv-card">
<div class="card-title">修飾語</div>
<div class="card-content">at the station, last week</div>
</div>
</div>
</div>

</div>

</body>
</html>
```

---

#### 3. 日本語解説の統合パターン

英文解析の結果を日本語でより深く理解するための、異なるパターンを提案する。「どこに、どのタイミングで、どのくらいの量の解説を表示するか」という視点でデザインを考える。

##### バリエーション1: 構造に紐づいた解説パネル

英文の各要素（句、節）をクリックすると、画面右側の専用パネルに詳細な日本語解説が表示される、というインタラクティブなデザイン。

*   **特徴:** 画面を広く使い、ユーザーが知りたい部分だけを能動的にクリックして学習できる。文の構造全体を俯瞰しつつ、特定の箇所に焦点を当てて深掘りするのに適している。
*   **デザイン:**
    *   分析対象の英文を中央に配置。
    *   その下に、文の要素をカード形式で表示。
    *   画面の右側に、クリックした要素の解説が表示されるパネルを配置する。

**HTMLコード:**

```html
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>英文解析アプリ（解説パネル型）</title>
<style>
body {
font-family: 'Noto Sans JP', sans-serif;
background-color: #F8F9FA;
color: #343A40;
line-height: 1.6;
padding: 20px;
}
.container {
max-width: 1200px; /* 広めのコンテナ */
margin: 0 auto;
background-color: #FFFFFF;
border-radius: 12px;
box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
padding: 30px;
display: flex; /* Flexboxで左右に配置 */
}
.main-content {
flex: 2; /* 左側のコンテンツエリア */
padding-right: 20px;
}
.explanation-panel {
flex: 1; /* 右側の解説パネル */
background-color: #E6F0F8;
border-radius: 8px;
padding: 20px;
box-shadow: inset 0 0 5px rgba(0,0,0,0.05);
}
.explanation-panel h2 {
font-size: 1.2rem;
color: #34495E;
border-bottom: 1px solid #5DADE2;
padding-bottom: 5px;
margin-bottom: 15px;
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
.analysis-item-card {
background-color: #f9f9f9;
border: 1px solid #D9E2EC;
border-radius: 8px;
padding: 15px;
margin-bottom: 10px;
cursor: pointer; /* クリック可能にする */
transition: all 0.2s ease-in-out;
}
.analysis-item-card:hover {
background-color: #e0eaf5;
border-color: #5DADE2;
}

/* 色分けクラス */
.verb { color: #D9534F; font-weight: bold; }
.noun, .pronoun { color: #5DADE2; font-weight: bold; }
.adjadv { color: #82E0AA; font-weight: bold; }
.prepconj, .relative { color: #B2BABB; font-weight: bold; }
.article { color: #F5DEB3; font-weight: bold; }
</style>
</head>
<body>

<div class="container">
<div class="main-content">
<h1>英文解析アプリ（解説パネル型）</h1>

<div class="sample-sentence">
<span class="prepconj">When</span> <span class="pronoun">I</span> <span class="verb">arrived</span> <span class="prepconj">at</span> <span class="article">the</span> <span class="noun">station</span><span class="comma">,</span>
<span class="pronoun">she</span> <span class="verb">was</span> <span class="verb">reading</span> <span class="article">a</span> <span class="noun">book</span> <span class="relative">that</span> <span class="pronoun">I</span> <span class="verb">had</span> <span class="verb">given</span> <span class="pronoun">her</span> <span class="adjadv">last</span> <span class="noun">week</span><span class="comma">.</span>
</div>

<h2>文の要素</h2>
<div class="analysis-item-card" onclick="showExplanation('clause1')">
<strong>副詞節:</strong> <span class="prepconj">When I arrived at the station</span>
</div>
<div class="analysis-item-card" onclick="showExplanation('clause2')">
<strong>主節:</strong> <span class="pronoun">she was reading a book</span>
</div>
<div class="analysis-item-card" onclick="showExplanation('clause3')">
<strong>関係節:</strong> <span class="relative">that I had given her last week</span>
</div>

</div>

<div class="explanation-panel" id="explanationPanel">
<h2>解説</h2>
<p>要素をクリックすると、ここに詳細な解説が表示されます。</p>
</div>

<script>
function showExplanation(itemId) {
  const panel = document.getElementById('explanationPanel');
  let explanation = '';
  switch(itemId) {
    case 'clause1':
      explanation = 'この部分は「いつ」駅に着いたかという時を表す副詞節です。主節の動詞 (was reading) を修飾しています。';
      break;
    case 'clause2':
      explanation = 'この文の主要な情報を含む主節です。彼女が本を読んでいたという動作を表します。';
      break;
    case 'clause3':
      explanation = '直前の名詞 (book) を修飾する関係節です。「that」は関係代名詞で、目的格として使われています。';
      break;
    default:
      explanation = '要素をクリックすると、ここに詳細な解説が表示されます。';
  }
  panel.innerHTML = '<h2>解説</h2>' + '<p>' + explanation + '</p>';
}
</script>

</body>
</html>
```

##### バリエーション2: ステップごとの詳細解説

各ステップ（品詞、句・節、文全体）ごとに、折りたたみ可能な詳細解説セクションを設けるデザイン。

*   **特徴:** ユーザーは、自分のペースで各ステップの解説を「開いたり閉じたり」できる。文法事項ごとにまとまった解説をじっくり読みたい場合に適している。

**HTMLコード:**

```html
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>英文解析アプリ（ステップごとの解説型）</title>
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
}
.analysis-section h2 {
font-size: 1.4rem;
font-weight: 700;
color: #34495E;
border-bottom: 2px solid #5DADE2;
padding-bottom: 8px;
margin-bottom: 1rem;
cursor: pointer; /* クリック可能にする */
}
.analysis-section h2:hover {
color: #5DADE2;
}
.explanation-content {
display: none; /* 初期状態では非表示 */
padding: 15px;
background-color: #f0f4f8;
border-radius: 8px;
margin-top: -10px; /* h2との隙間を詰める */
}
.explanation-content p {
margin-bottom: 0.5rem;
}

/* 色分けクラス */
.verb { color: #D9534F; font-weight: bold; }
.noun, .pronoun { color: #5DADE2; font-weight: bold; }
.adjadv { color: #82E0AA; font-weight: bold; }
.prepconj, .relative { color: #B2BABB; font-weight: bold; }
.article { color: #F5DEB3; font-weight: bold; }
</style>
</head>
<body>

<div class="container">
<h1>英文解析アプリ（ステップごとの解説型）</h1>

<div class="sample-sentence">
<span class="prepconj">When</span> <span class="pronoun">I</span> <span class="verb">arrived</span> <span class="prepconj">at</span> <span class="article">the</span> <span class="noun">station</span><span class="comma">,</span>
<span class="pronoun">she</span> <span class="verb">was</span> <span class="verb">reading</span> <span class="article">a</span> <span class="noun">book</span> <span class="relative">that</span> <span class="pronoun">I</span> <span class="verb">had</span> <span class="verb">given</span> <span class="pronoun">her</span> <span class="adjadv">last</span> <span class="noun">week</span><span class="comma">.</span>
</div>

<div class="analysis-section">
<h2 onclick="toggleExplanation('step1')">ステップ1: 単語レベルの分析（品詞） ▼</h2>
<div id="step1" class="explanation-content">
<p>英文を構成する一つ一つの単語が、どのような「品詞」の役割を持っているかを確認します。品詞は文の骨格を理解する上で最も基本的な情報です。</p>
<pre>
- <span class="prepconj">When</span> (<span style="color:#B2BABB;">接続詞</span>)
- <span class="pronoun">I</span> (<span style="color:#5DADE2;">代名詞</span>)
- <span class="verb">arrived</span> (<span style="color:#D9534F;">動詞 / 過去形</span>)
- <span class="prepconj">at</span> (<span style="color:#B2BABB;">前置詞</span>)
- <span class="article">the</span> (<span style="color:#F5DEB3;">冠詞</span>)
- <span class="noun">station</span> (<span style="color:#5DADE2;">名詞</span>)
- <span class="comma">,</span> (コンマ)
- <span class="pronoun">she</span> (<span style="color:#5DADE2;">代名詞</span>)
- <span class="verb">was</span> (<span style="color:#D9534F;">助動詞 / be動詞 過去形</span>)
- <span class="verb">reading</span> (<span style="color:#D9534F;">動詞 / 現在分詞</span>)
- <span class="article">a</span> (<span style="color:#F5DEB3;">冠詞</span>)
- <span class="noun">book</span> (<span style="color:#5DADE2;">名詞</span>)
- <span class="relative">that</span> (<span style="color:#B2BABB;">関係代名詞</span>)
- <span class="pronoun">I</span> (<span style="color:#5DADE2;">代名詞</span>)
- <span class="verb">had</span> (<span style="color:#D9534F;">助動詞 / 過去完了形</span>)
- <span class="verb">given</span> (<span style="color:#D9534F;">動詞 / 過去分詞</span>)
- <span class="pronoun">her</span> (<span style="color:#5DADE2;">代名詞</span>)
- <span class="adjadv">last</span> (<span style="color:#82E0AA;">形容詞</span>)
- <span class="noun">week</span> (<span style="color:#5DADE2;">名詞</span>)
</pre>
</div>
</div>

<div class="analysis-section">
<h2 onclick="toggleExplanation('step2')">ステップ2: 句・節レベルの分析 ▼</h2>
<div id="step2" class="explanation-content">
<p>単語がいくつか集まって意味のまとまりを作る「句」や、主語と動詞を含む「節」を見つけ、それぞれの種類を特定します。文の構造を理解する上で非常に重要です。</p>
<pre>
句（Phrase）
- <span class="prepconj">at the station</span> (<span style="color:#B2BABB;">前置詞句 / arrived を修飾</span>)
- <span class="noun">a book</span> (<span style="color:#5DADE2;">名詞句</span>)
- <span class="adjadv">last week</span> (<span style="color:#82E0AA;">副詞句</span>)

節（Clause）
- 副詞節: <span class="prepconj">When I arrived at the station</span>
- 主節: <span class="pronoun">she was reading a book that I had given her last week</span>
- 関係節: <span class="relative">that I had given her last week</span>
</pre>
</div>
</div>

<div class="analysis-section">
<h2 onclick="toggleExplanation('step3')">ステップ3: 文全体の分析 ▼</h2>
<div id="step3" class="explanation-content">
<p>文全体の骨格となる「文型」や、文がどのような目的で使われているか（機能）、そして文が単一か複数かの構造を確認します。</p>
<pre>
文型
- 副詞節: <span class="verb">第1文型 (S + V)</span> → I arrived
- 主節: <span class="verb">第3文型 (S + V + O)</span> → she was reading a book
- 関係節: <span class="verb">第4文型 (S + V + O + O)</span> → I had given her a book

文の機能: <span class="noun">平叙文（Declarative）</span>
文の構造: <span class="prepconj">複文（Complex sentence）</span>
</pre>
</div>
</div>

<script>
function toggleExplanation(stepId) {
  const content = document.getElementById(stepId);
  if (content.style.display === 'block') {
    content.style.display = 'none';
  } else {
    content.style.display = 'block';
  }
}
</script>

</body>
</html>
```
