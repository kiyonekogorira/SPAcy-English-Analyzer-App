# 英文解析フローチャートの視覚化 (English Parsing Flowchart Visualization)

このドキュメントでは、英文解析のプロセスを視覚的に理解するためのフローチャートをSVG/HTML形式で提供します。これは、`English_Grammar_Parsing_Criteria.md`で定義された判定ロジックを、より直感的に追えるようにするためのものです。

---

## 1. フローチャートの概要

このフローチャートは、英文を解析する際の主要なステップ（STEP 1〜STEP 8）と、各ステップにおける判定の分岐を示しています。

*   **ステップ (Step)**: 長方形のボックスで示され、主要な解析フェーズを表します。
*   **判定 (Decision)**: 菱形（ここでは長方形で表現）のボックスで示され、Yes/Noの分岐を伴う質問を表します。
*   **結果/終端 (Terminal)**: 緑色のボックスで示され、解析結果や最終的な分類を表します。
*   **矢印 (Arrow)**: 各ステップ間の流れや判定の分岐を示します。

---

## 2. 英文解析 判定フローチャート (SVG/HTML)

以下のSVGベースのHTMLコードは、英文解析の全プロセス（STEP 1〜STEP 8）を統合したフローチャートです。このコードをHTMLファイルとして保存し、ブラウザで開くことでインタラクティブなフローチャートとして閲覧できます。

```html
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>英文解析 判定フローチャート 全体版</title>
<style>
  body { font-family: "Yu Gothic", sans-serif; background:#FAFBFD; margin:20px; color:#333; }
  h1 { text-align: center; margin-bottom: 1rem; }
  svg { max-width: 100%; height: auto; display: block; margin: 0 auto; }
  .step { fill: #8CB3D9; stroke: #335577; stroke-width: 1.5; }
  .decision { fill: #FFC27D; stroke: #CC6600; stroke-width: 1.5; }
  .terminal { fill: #9CD9A7; stroke: #3A7E2F; stroke-width: 1.5; }
  text { font-size: 12px; user-select:none; }
  .arrow { fill: none; stroke: #333; stroke-width: 1.5; marker-end: url(#arrowhead); }
  .label { font-size: 10px; fill:#333; }
</style>
</head>
<body>

<h1>英文解析 判定フローチャート 全体版</h1>

<svg viewBox="0 0 1000 2000" aria-label="判定フローチャート 全体版">

  <defs>
    <marker id="arrowhead" markerWidth="10" markerHeight="7" 
      refX="10" refY="3.5" orient="auto" >
      <polygon points="0 0, 10 3.5, 0 7" fill="#333" />
    </marker>
  </defs>

  <!-- START -->
  <rect x="450" y="20" width="100" height="40" rx="10" ry="10" class="terminal"/>
  <text x="500" y="45" text-anchor="middle" font-weight="bold" font-size="14">START</text>
  <line x1="500" y1="60" x2="500" y2="80" class="arrow" />

  <!-- STEP 1: 文の種類を判定 -->
  <rect x="350" y="80" width="300" height="60" rx="10" ry="10" class="step"/>
  <text x="500" y="115" text-anchor="middle" font-weight="bold" font-size="14">STEP 1: 文の種類を判定</text>
  <line x1="500" y1="140" x2="500" y2="160" class="arrow" />

  <rect x="350" y="160" width="300" height="60" rx="10" ry="10" class="decision"/>
  <text x="500" y="195" text-anchor="middle">文末が「?」か？</text>
  <line x1="500" y1="220" x2="350" y2="280" class="arrow" />
  <text x="310" y="270" class="label">はい → 疑問文</text>
  <line x1="650" y1="190" x2="750" y2="190" class="arrow" />
  <text x="700" y="180" class="label">いいえ</text>

  <rect x="750" y="160" width="200" height="60" rx="10" ry="10" class="decision"/>
  <text x="850" y="195" text-anchor="middle">文頭が動詞原形か？</text>
  <line x1="850" y1="220" x2="750" y2="280" class="arrow" />
  <text x="710" y="270" class="label">はい → 命令文</text>
  <line x1="950" y1="190" x2="950" y2="250" class="arrow" />
  <text x="960" y="240" class="label">いいえ</text>

  <rect x="750" y="250" width="200" height="60" rx="10" ry="10" class="decision"/>
  <text x="850" y="285" text-anchor="middle">文頭が What/How + 名詞など？</text>
  <line x1="850" y1="310" x2="750" y2="370" class="arrow" />
  <text x="710" y="360" class="label">はい → 感嘆文</text>
  <line x1="950" y1="280" x2="950" y2="340" class="arrow" />
  <text x="960" y="330" class="label">いいえ</text>

  <rect x="750" y="340" width="200" height="60" rx="10" ry="10" class="terminal"/>
  <text x="850" y="375" text-anchor="middle">平叙文</text>
  <line x1="500" y1="220" x2="500" y2="280" class="arrow" /> <!-- 疑問文からの接続 -->
  <line x1="500" y1="280" x2="500" y2="340" class="arrow" /> <!-- 命令文からの接続 -->
  <line x1="500" y1="340" x2="500" y2="400" class="arrow" /> <!-- 感嘆文からの接続 -->
  <line x1="500" y1="400" x2="500" y2="460" class="arrow" /> <!-- 平叙文からの接続 -->


  <!-- STEP 2: 文の構造を判定 -->
  <rect x="350" y="460" width="300" height="60" rx="10" ry="10" class="step"/>
  <text x="500" y="495" text-anchor="middle" font-weight="bold" font-size="14">STEP 2: 文の構造を判定</text>
  <line x1="500" y1="520" x2="500" y2="540" class="arrow" />

  <rect x="350" y="540" width="300" height="60" rx="10" ry="10" class="decision"/>
  <text x="500" y="575" text-anchor="middle">主節が1つだけか？</text>
  <line x1="500" y1="600" x2="350" y2="660" class="arrow" />
  <text x="310" y="650" class="label">はい → 単文</text>
  <line x1="650" y1="570" x2="750" y2="570" class="arrow" />
  <text x="700" y="560" class="label">いいえ</text>

  <rect x="750" y="540" width="200" height="60" rx="10" ry="10" class="decision"/>
  <text x="850" y="575" text-anchor="middle">等位接続詞で節がつながる？</text>
  <line x1="850" y1="600" x2="750" y2="660" class="arrow" />
  <text x="710" y="650" class="label">はい → 重文</text>
  <line x1="950" y1="570" x2="950" y2="630" class="arrow" />
  <text x="960" y="620" class="label">いいえ</text>

  <rect x="750" y="630" width="200" height="60" rx="10" ry="10" class="decision"/>
  <text x="850" y="665" text-anchor="middle">従属接続詞で副詞節がある？</text>
  <line x1="850" y1="690" x2="750" y2="750" class="arrow" />
  <text x="710" y="740" class="label">はい → 複文</text>
  <line x1="950" y1="660" x2="950" y2="720" class="arrow" />
  <text x="960" y="710" class="label">いいえ</text>

  <rect x="750" y="720" width="200" height="60" rx="10" ry="10" class="terminal"/>
  <text x="850" y="755" text-anchor="middle">重複文</text>
  <line x1="500" y1="600" x2="500" y2="660" class="arrow" /> <!-- 単文からの接続 -->
  <line x1="500" y1="660" x2="500" y2="720" class="arrow" /> <!-- 重文からの接続 -->
  <line x1="500" y1="720" x2="500" y2="780" class="arrow" /> <!-- 複文からの接続 -->
  <line x1="500" y1="780" x2="500" y2="840" class="arrow" /> <!-- 重複文からの接続 -->


  <!-- STEP 3: 句・節の判定 -->
  <rect x="350" y="840" width="300" height="60" rx="10" ry="10" class="step"/>
  <text x="500" y="875" text-anchor="middle" font-weight="bold" font-size="14">STEP 3: 句・節の判定</text>
  <line x1="500" y1="900" x2="500" y2="920" class="arrow" />

  <rect x="350" y="920" width="300" height="60" rx="10" ry="10" class="decision"/>
  <text x="500" y="955" text-anchor="middle">主語＋動詞を含むか？</text>
  <line x1="500" y1="980" x2="350" y2="1040" class="arrow" />
  <text x="310" y="1030" class="label">はい → 節</text>
  <line x1="650" y1="950" x2="750" y2="950" class="arrow" />
  <text x="700" y="940" class="label">いいえ</text>

  <rect x="750" y="920" width="200" height="60" rx="10" ry="10" class="terminal"/>
  <text x="850" y="955" text-anchor="middle">句</text>
  <line x1="500" y1="1040" x2="500" y2="1100" class="arrow" /> <!-- 節からの接続 -->
  <line x1="500" y1="980" x2="500" y2="1040" class="arrow" /> <!-- 句からの接続 -->


  <!-- STEP 4: 単語（品詞）の判定 -->
  <rect x="350" y="1100" width="300" height="60" rx="10" ry="10" class="step"/>
  <text x="500" y="1135" text-anchor="middle" font-weight="bold" font-size="14">STEP 4: 単語（品詞）の判定</text>
  <line x1="500" y1="1160" x2="500" y2="1180" class="arrow" />

  <rect x="350" y="1180" width="300" height="60" rx="10" ry="10" class="decision"/>
  <text x="500" y="1215" text-anchor="middle">単語の品詞を特定</text>
  <line x1="500" y1="1240" x2="500" y2="1300" class="arrow" />


  <!-- STEP 5: 文型の判定 -->
  <rect x="350" y="1300" width="300" height="60" rx="10" ry="10" class="step"/>
  <text x="500" y="1335" text-anchor="middle" font-weight="bold" font-size="14">STEP 5: 文型の判定</text>
  <line x1="500" y1="1360" x2="500" y2="1380" class="arrow" />

  <rect x="350" y="1380" width="300" height="60" rx="10" ry="10" class="decision"/>
  <text x="500" y="1415" text-anchor="middle">主語＋動詞の構造は？</text>
  <line x1="500" y1="1440" x2="500" y2="1500" class="arrow" />


  <!-- STEP 6: 動詞の詳細判定 -->
  <rect x="350" y="1500" width="300" height="60" rx="10" ry="10" class="step"/>
  <text x="500" y="1535" text-anchor="middle" font-weight="bold" font-size="14">STEP 6: 動詞の詳細判定</text>
  <line x1="500" y1="1560" x2="500" y2="1580" class="arrow" />

  <rect x="350" y="1580" width="300" height="60" rx="10" ry="10" class="decision"/>
  <text x="500" y="1615" text-anchor="middle">時制・相・態・法を特定</text>
  <line x1="500" y1="1640" x2="500" y2="1700" class="arrow" />


  <!-- STEP 7: 修飾語の判定 -->
  <rect x="350" y="1700" width="300" height="60" rx="10" ry="10" class="step"/>
  <text x="500" y="1735" text-anchor="middle" font-weight="bold" font-size="14">STEP 7: 修飾語の判定</text>
  <line x1="500" y1="1760" x2="500" y2="1780" class="arrow" />

  <rect x="350" y="1780" width="300" height="60" rx="10" ry="10" class="decision"/>
  <text x="500" y="1815" text-anchor="middle">前置・後置・副詞修飾を特定</text>
  <line x1="500" y1="1840" x2="500" y2="1900" class="arrow" />


  <!-- STEP 8: 意味的役割の判定 -->
  <rect x="350" y="1900" width="300" height="60" rx="10" ry="10" class="step"/>
  <text x="500" y="1935" text-anchor="middle" font-weight="bold" font-size="14">STEP 8: 意味的役割の判定</text>
  <line x1="500" y1="1960" x2="500" y2="1980" class="arrow" />

  <rect x="350" y="1980" width="300" height="60" rx="10" ry="10" class="terminal"/>
  <text x="500" y="2015" text-anchor="middle" font-weight="bold" font-size="14">ゴール: 全体構造と意味把握</text>

</svg>

</body>
</html>
```
