# 日本語・英語文法マッピング：助詞・前置詞・接続詞の統合マトリクス (Japanese-English Grammar Mapping: Integrated Particle-Preposition-Conjunction Matrix)

このドキュメントは、日本語の助詞が英語の前置詞や接続詞にどのように対応するかを体系的にマッピングしたものです。日本語話者が英語の表現を理解・生成する際の助けとなることを目的としています。

---

## 1. 統合マトリクスの概要

日本語の助詞、英語の前置詞、英語の接続詞を意味カテゴリ別に統合し、相互の対応関係を視覚的に分かりやすく示します。これにより、日本語のニュアンスが英語でどのように表現されるか、またその逆も理解しやすくなります。

### 意味カテゴリと色分け

*   **時間**: 青系
*   **空間**: 緑系
*   **原因・理由**: オレンジ系
*   **条件・譲歩**: 紫系
*   **比較・程度**: 赤系
*   **並列・追加**: ピンク系
*   **その他**: 灰色系

---

## 2. 双方向辞書マトリクス（テキスト版）

### 日本語助詞 ↔ 英語前置詞・接続詞 対応表

| 日本語助詞 | 主な意味・用法 | 対応する前置詞（英語） | 対応する接続詞（英語） | 意味カテゴリ |
| :--------- | :------------- | :--------------------- | :--------------------- | :----------- |
| が         | 主語・存在     | (なし)                 | (なし)                 | その他       |
| は         | 主題・話題     | (なし)                 | (なし)                 | その他       |
| を         | 目的語・対象   | (なし)                 | (なし)                 | その他       |
| に         | 到達点・時刻・方向 | to, at, in, on, into   | when, as               | 時間 / 空間  |
| へ         | 方向           | to, toward(s)          | (なし)                 | 空間         |
| で         | 場所・手段     | at, in, by, with       | while, as              | 空間 / 時間  |
| から       | 出発点・原因   | from, since, because of | since, because         | 空間 / 時間 / 原因 |
| まで       | 到達点・期限   | to, until, till        | until, till            | 時間 / 空間  |
| より       | 比較基準       | than                   | than                   | 比較・程度   |
| の         | 所有・属性     | of, 's                 | (なし)                 | その他       |
| と         | 共同行為・引用 | with, and, as          | and                    | 並列・追加   |
| や         | 例示・並列     | including              | as well as             | 並列・追加   |
| ので       | 原因・理由     | because of             | because                | 原因・理由   |
| けれど(も) | 逆接           | despite, in spite of   | although, though       | 条件・譲歩   |
| もし       | 条件           | in case of             | if, unless             | 条件・譲歩   |
| けれども   | 逆接           | despite, in spite of   | although, though       | 条件・譲歩   |
| によって   | 原因・手段     | by, due to             | in that                | 原因 / 手段  |

---

## 3. インタラクティブHTML版（色分け＋クリックで詳細）

以下のHTMLコードは、助詞・前置詞・接続詞の対応関係をインタラクティブに表示するマトリクスです。各項目をクリックすると、その詳細な用法例が表示されます。

```html
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8" />
<title>助詞・前置詞・接続詞 三者リンクマトリクス</title>
<style>
  body { font-family: Arial, sans-serif; background: #f0f4f8; padding: 20px; }
  table { border-collapse: collapse; width: 100%; max-width: 900px; margin: auto; }
  th, td { border: 1px solid #aaa; padding: 8px 12px; text-align: center; cursor: pointer; }
  th { background: #333; color: white; }
  tr:hover { background: #ddd; }
  .blue { background-color: #a6c8ff; }     /* 時間 */
  .green { background-color: #a7e0a1; }    /* 空間 */
  .orange { background-color: #f9cb9c; }   /* 原因 */
  .purple { background-color: #c5a1e5; }   /* 条件・譲歩 */
  .red { background-color: #f2a2a2; }      /* 比較 */
  .pink { background-color: #f5a1da; }     /* 並列 */
  .details { display: none; margin: 10px 0 30px 0; padding: 15px; background: white; border: 1px solid #999; border-radius: 8px; max-width: 900px; margin-left: auto; margin-right: auto;}
  .detail-title { font-weight: bold; margin-bottom: 8px; font-size: 1.1em; }
  a { color: #0066cc; text-decoration: none; }
  a:hover { text-decoration: underline; } /* Added hover effect for links */
</style>
<script>
  function toggleDetail(id) {
    const el = document.getElementById(id);
    if (!el) return;
    if(el.style.display === 'block') {
      el.style.display = 'none';
    } else {
      // Close other open details
      document.querySelectorAll('.details').forEach(d => {
        if(d !== el) d.style.display = 'none';
      });
      el.style.display = 'block';
      el.scrollIntoView({behavior: 'smooth', block: 'start'});
    }
  }
</script>
</head>
<body>

<h2>助詞・前置詞・接続詞 三者リンクマトリクス</h2>
<p>色は意味カテゴリ別です。クリックで詳細を表示／非表示。</p>

<table>
  <thead>
    <tr>
      <th>助詞（日本語）</th>
      <th>前置詞（英語）</th>
      <th>接続詞（英語）</th>
      <th>意味カテゴリ</th>
    </tr>
  </thead>
  <tbody>
    <tr class="blue" onclick="toggleDetail('detail-ni')">
      <td><a href="javascript:void(0)">に</a></td>
      <td><a href="javascript:void(0)">to</a></td>
      <td><a href="javascript:void(0)">when</a></td>
      <td>時間 / 空間</td>
    </tr>
    <tr class="green" onclick="toggleDetail('detail-he')">
      <td><a href="javascript:void(0)">へ</a></td>
      <td><a href="javascript:void(0)">towards</a></td>
      <td><a href="javascript:void(0)">as</a></td>
      <td>空間</td>
    </tr>
    <tr class="green blue" onclick="toggleDetail('detail-de')">
      <td><a href="javascript:void(0)">で</a></td>
      <td><a href="javascript:void(0)">at</a></td>
      <td><a href="javascript:void(0)">while</a></td>
      <td>空間 / 時間</td>
    </tr>
    <tr class="green blue orange" onclick="toggleDetail('detail-kara')">
      <td><a href="javascript:void(0)">から</a></td>
      <td><a href="javascript:void(0)">from</a></td>
      <td><a href="javascript:void(0)">since</a></td>
      <td>空間 / 時間 / 原因</td>
    </tr>
    <tr class="blue green" onclick="toggleDetail('detail-made')">
      <td><a href="javascript:void(0)">まで</a></td>
      <td><a href="javascript:void(0)">until</a></td>
      <td><a href="javascript:void(0)">till</a></td>
      <td>時間 / 空間</td>
    </tr>
    <tr class="orange" onclick="toggleDetail('detail-node')">
      <td><a href="javascript:void(0)">ので</a></td>
      <td><a href="javascript:void(0)">because of</a></td>
      <td><a href="javascript:void(0)">because</a></td>
      <td>原因</td>
    </tr>
    <tr class="orange green" onclick="toggleDetail('detail-niyotte')">
      <td><a href="javascript:void(0)">によって</a></td>
      <td><a href="javascript:void(0)">by</a></td>
      <td><a href="javascript:void(0)">in that</a></td>
      <td>原因 / 手段</td>
    </tr>
    <tr class="pink" onclick="toggleDetail('detail-to')">
      <td><a href="javascript:void(0)">と</a></td>
      <td><a href="javascript:void(0)">with</a></td>
      <td><a href="javascript:void(0)">and</a></td>
      <td>並列・追加</td>
    </tr>
    <tr class="pink" onclick="toggleDetail('detail-ya')">
      <td><a href="javascript:void(0)">や</a></td>
      <td><a href="javascript:void(0)">including</a></td>
      <td><a href="javascript:void(0)">as well as</a></td>
      <td>並列・追加</td>
    </tr>
    <tr class="red" onclick="toggleDetail('detail-yori')">
      <td><a href="javascript:void(0)">より</a></td>
      <td><a href="javascript:void(0)">than</a></td>
      <td><a href="javascript:void(0)">than</a></td>
      <td>比較</td>
    </tr>
  </tbody>
</table>

<!-- 詳細情報 -->
<div id="detail-ni" class="details">
  <div class="detail-title">助詞「に」／前置詞「to」／接続詞「when」</div>
  <p><b>意味カテゴリ：</b>時間 / 空間</p>
  <p><b>用法例：</b></p>
  <ul>
    <li><b>助詞「に」</b>：場所や時点を示す。「学校に行く」「3時に会う」</li>
    <li><b>前置詞「to」</b>：方向・到達点を示す。「go to school」「talk to him」</li>
    <li><b>接続詞「when」</b>：時間を表す副詞節を導く。「When I arrived, ...」</li>
  </ul>
</div>

<div id="detail-he" class="details">
  <div class="detail-title">助詞「へ」／前置詞「towards」／接続詞「as」</div>
  <p><b>意味カテゴリ：</b>空間</p>
  <p><b>用法例：</b></p>
  <ul>
    <li><b>助詞「へ」</b>：方向を示す。「家へ帰る」</li>
    <li><b>前置詞「towards」</b>：方向や傾向を示す。「walk towards the park」</li>
    <li><b>接続詞「as」</b>：理由や同時進行を表す接続詞。「As I was leaving, ...」</li>
  </ul>
</div>

<div id="detail-de" class="details">
  <div class="detail-title">助詞「で」／前置詞「at」／接続詞「while」</div>
  <p><b>意味カテゴリ：</b>空間 / 時間</p>
  <p><b>用法例：</b></p>
  <ul>
    <li><b>助詞「で」</b>：場所や手段。「駅で待つ」「バスで行く」</li>
    <li><b>前置詞「at」</b>：特定の場所や時点。「at the station」「at 5 o'clock」</li>
    <li><b>接続詞「while」</b>：同時進行を表す。「While I was reading, ...」</li>
  </ul>
</div>

<div id="detail-kara" class="details">
  <div class="detail-title">助詞「から」／前置詞「from」／接続詞「since」</div>
  <p><b>意味カテゴリ：</b>空間 / 時間 / 原因</p>
  <p><b>用法例：</b></p>
  <ul>
    <li><b>助詞「から」</b>：起点・理由。「東京から来た」「疲れたから休む」</li>
    <li><b>前置詞「from」</b>：起点・出発。「from Tokyo」「from the start」</li>
    <li><b>接続詞「since」</b>：起点時点や理由。「Since he left, ...」「Since you are here, ...」</li>
  </ul>
</div>

<div id="detail-made" class="details">
  <div class="detail-title">助詞「まで」／前置詞「until」／接続詞「till」</div>
  <p><b>意味カテゴリ：</b>時間 / 空間</p>
  <p><b>用法例：</b></p>
  <ul>
    <li><b>助詞「まで」</b>：終了点を示す。「5時まで勉強する」</li>
    <li><b>前置詞「until」</b>：終了時点を示す。「until tomorrow」「until the end」</li>
    <li><b>接続詞「till」</b>：終了までの期間を示す副詞節接続詞。「Till I return, ...」</li>
  </ul>
</div>

<div id="detail-node" class="details">
  <div class="detail-title">助詞「ので」／前置詞「because of」／接続詞「because」</div>
  <p><b>意味カテゴリ：</b>原因</p>
  <p><b>用法例：</b></p>
  <ul>
    <li><b>助詞「ので」</b>：理由を示す。「雨が降ったので、試合は中止」</li>
    <li><b>前置詞「because of」</b>：原因を示す。「Because of the rain, the game was cancelled」</li>
    <li><b>接続詞「because」</b>：理由節を導く。「Because it rained, ...」</li>
  </ul>
</div>

<div id="detail-niyotte" class="details">
  <div class="detail-title">助詞「によって」／前置詞「by」／接続詞「in that」</div>
  <p><b>意味カテゴリ：</b>原因 / 手段</p>
  <p><b>用法例：</b></p>
  <ul>
    <li><b>助詞「によって」</b>：方法・原因を示す。「法律によって変わる」</li>
    <li><b>前置詞「by」</b>：手段・原因を示す。「by train」「by mistake」</li>
    <li><b>接続詞「in that」</b>：理由節を導くフォーマル表現。「He is fortunate in that ...」</li>
  </ul>
</div>

<div id="detail-to" class="details">
  <div class="detail-title">助詞「と」／前置詞「with」／接続詞「and」</div>
  <p><b>意味カテゴリ：</b>並列・追加</p>
  <p><b>用法例：</b></p>
  <ul>
    <li><b>助詞「と」</b>：並列を示す。「友達と話す」</li>
    <li><b>前置詞「with」</b>：付帯・同行を示す。「with friends」</li>
    <li><b>接続詞「and」</b>：並列を示す。「He likes apples and oranges」</li>
  </ul>
</div>

<div id="detail-ya" class="details">
  <div class="detail-title">助詞「や」／前置詞「including」／接続詞「as well as」</div>
  <p><b>意味カテゴリ：</b>並列・追加</p>
  <p><b>用法例：</b></p>
  <ul>
    <li><b>助詞「や」</b>：例示・並列。「リンゴやバナナ」</li>
    <li><b>前置詞「including」</b>：含むことを示す。「including fruits」</li>
    <li><b>接続詞「as well as」</b>：並列的に付け加える。「He sings as well as dances」</li>
  </ul>
</div>

<div id="detail-yori" class="details">
  <div class="detail-title">助詞「より」／前置詞「than」／接続詞「than」</div>
  <p><b>意味カテゴリ：</b>比較</p>
  <p><b>用法例：</b></p>
  <ul>
    <li><b>助詞「より」</b>：比較基準を示す。「私より背が高い」</li>
    <li><b>前置詞「than」</b>：比較対象を示す。「taller than me」</li>
    <li><b>接続詞「than」</b>：比較節を導く。「He is taller than I am.」</li>
  </ul>
</div>

</body>
</html>
```
