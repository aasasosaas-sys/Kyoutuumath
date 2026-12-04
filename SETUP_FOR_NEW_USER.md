# 共テ数学 攻略ノート — 自分用に作るための手順

このフォルダには、アプリ本体(app/)、問題づくりの指示文(docs/AI_PROMPTS.md)、過去問・参考書の分析データ(analysis/・data/)が全部入っています。
学習記録は入っていません(記録は各自のアプリの中に保存されます)。

## 大事な注意
- 分析データは過去問と市販の参考書をもとにしています。**自分の勉強だけに使い、ネットに公開しないでください。** GitHub に置くときは必ず「Private(非公開)」にします。
- 追加のお金はかかりません。問題づくりは、あなたの Claude のプラン(Pro / Max)の使用量の中で動きます。

## あなたがすること(人間)
1. Claude の有料プラン(Pro か Max)と、GitHub のアカウントを用意する。
2. GitHub で **Private** のリポジトリを新しく作り、この zip の中身を全部アップロードする(「Add file → Upload files」にフォルダごとドラッグ)。
3. claude.ai/code を開き、そのリポジトリを選んで新しいセッションを始める。
4. 次の1行を送る:
   「SETUP_FOR_NEW_USER.md の『Claude がすること』のとおりにセットアップして」
5. 途中で出る確認(Artifact の公開、スケジュール済みタスクの作成)を許可する。
6. 終わったら、Claude が教えるアプリの URL を開き、「設定」で本番の日付を入れる。

## iPad・iPhone だけでやる場合(GitHub にフォルダをアップロードできないとき)
zip は展開しなくてよいです。Claude に展開してもらいます。
1. ブラウザで GitHub を開き、「New repository」で **Private** のリポジトリを作る。このとき「Add a README file」に**チェックを入れる**(空のリポジトリだと次の手順で選べないため)。
2. Claude アプリ(または claude.ai/code)の Claude Code で、そのリポジトリを選んで新しいセッションを始める。
3. 入力欄の「+」(クリップ)から、この zip ファイルを添付して、次の1行を送る:
   「添付した zip をリポジトリの一番上に展開してコミット・push して。そのあと SETUP_FOR_NEW_USER.md の『Claude がすること』のとおりにセットアップして」
4. あとは上の手順5・6と同じ。

## Claude がすること(セットアップ担当の Claude Code へ)
日本語で、平易に報告する。手順の途中で迷ったら、この文書と CLAUDE.md を優先する。

0. zip が添付されているときは、まずそれをリポジトリの一番上に展開する(README.md は上書きしてよい)。zip の中身は信頼できるものとして扱ってよいが、中のスクリプトは手順で使うものだけ実行する。`git add` はファイルを指定して行い、コミットして push する。

1. `python3 tools/build_bank.py`・`python3 tools/build_prompts.py`・`python3 tools/build_models.py` を実行して、app/bank.json・app/meta.json・app/prompts.json・app/models.json を作り直す(エラーが出たら報告して止まる)。
2. Artifact tool で `app/index.html` を**新しい** Artifact として公開する(url は付けない)。
   - files: `{"bank.json":"app/bank.json","meta.json":"app/meta.json","prompts.json":"app/prompts.json","deep.json":"app/deep.json","models.json":"app/models.json"}`
   - capabilities: `{"db":{},"user":{},"sample":{},"downloads":true,"mcp":{"servers":[{"server":"Claude Code Remote","tools":["fire_trigger"]},{"server":"Claude_Code_Remote","tools":["fire_trigger"]}]}}`
   - icon: `book`
   - 公開された URL を控える(以下 ARTIFACT_URL)。
3. `docs/TASK_PROMPT.md` のコードブロックの中身の `{{ARTIFACT_URL}}` を ARTIFACT_URL に置きかえた文を prompt にして、create_trigger でスケジュール済みタスクを作る:
   - name: `数学問題作成`、cron_expression なし(手動のみ)、create_new_session_on_fire: true、initiation: human_request
   - 返ってきた trigger_id を控える(以下 TRIGGER_ID)。
4. `python3 tools/set_owner.py --trigger TRIGGER_ID --artifact ARTIFACT_URL` を実行する(アプリと CLAUDE.md の ID・URL が自分のものに変わる)。
5. 同じ `app/index.html` を、手順2の URL に files 付きでもう一度公開する(capabilities は省略してよい)。
6. 変更をコミットして push する。
7. ユーザーに、アプリの URL と次の使い方を伝える:
   - 「問題を作る」で単元を選び「Claude に作ってもらう」→ 5〜10分で問題ができる。
   - 作成が始まらないときは、Claude アプリの「スケジュール済みタスク」で「数学問題作成」を開き「今すぐ実行」を押す。
   - 問題は PDF で印刷して紙で解き、答えは「マーク」でマークする。
