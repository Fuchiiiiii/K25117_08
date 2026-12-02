from flask import Flask, request, render_template
from datetime import datetime # 日付の扱いを行うためにdatetimeをインポート
import random # ランダムデータ作成のためのライブラリ

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや占いアプリへのリンクを配置するだけ）
@app.route('/') # ルートディレクトリにいる時に以下の関数が実行される。このルートディレクトリがプロジェクトのトップである。
def index():
    return render_template('index.html') # 関数により、HTMLのテンプレートを呼び出してそれに従ってHTMLを組み立ててもらう。サーバ→クライアントにHTMLを返す。


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken') # /から始まるのでルートディレクトリ直下。じゃんけんの手や名前を入力する画面のページ。
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html') # HTMLをテンプレートから組み立てて呼び出して表示させる


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"]) # ディレクトリがパスで指定されてる。POSTメソッドが指定されるのでじゃんけんの演算を行うとわかる。
def janken_play():
    # <input type="text" id="your_name" name="name">
    name = request.form.get("name") # cssのname属性に対してこっちは変数のnameが対応している。
    if not name:
        name = "名無しさん"

    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None) # "hand"の値がなければNoneが引数となる。3種類のボタンの"hand"の中から1つ選ばれてるのでそれを特定(取得)する

    # 接待モードの実装
    is_settai = request.form.get("is_settai", None) # form(ページの入力欄)からチェックボックスの状態を取得

    # 接待モードがオンの時
    if is_settai == "on":
        if hand is None: # 手を指定してない場合は強制的に自分の手をグーにして考える
            hand = "rock"

        if hand == "rock":
            cpu = "scissor"

        elif hand == "scissor":
            cpu = "paper"

        elif hand == "paper":
            cpu = "rock"

    # 接待モードがオンでない時
    else:
        cpu = random.choice(["rock", "scissor", "paper"]) # リストの中からランダムに選ぶ


    # じゃんけん処理
    is_win = False # 勝敗のフラグ
    if hand == cpu:
        result_message = "あいこ"
    else:
        # 自分がグーを出した時
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        # 自分がチョキを出した時
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        # 自分がパーを出した時
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        # 手を選ばなかった時
        else:
            result_message = "後出しはダメです。"

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    # じゃんけんの手を選んだ画面の遷移後の画面で結果表示のためのHTMLをテンプレートから組み立てる。
    return render_template('janken_play.html',
                            result_message=result_message,
                            name=name,
                            hand=hand,
                            cpu=cpu,
                            is_win=is_win)

# 4. 占いアプリの入力フォーム
@app.route('/uranai') # /から始まるのでルートディレクトリ直下。占いのために生年月日と名前を入力する画面のページ。
def uranai():
    # 占いの入力画面のテンプレートを呼び出し
    return render_template('uranai_form.html') # HTMLをテンプレートから組み立てて呼び出して表示させる

# 5. 占いデータ送信先と占い結果表示画面
@app.route('/uranai/play', methods=["POST"]) # ディレクトリがパスで指定されてる。POSTメソッドが指定されるので占いの演算を行うとわかる。
def uranai_play():
    # 名前と生年月日を取得
    name = request.form.get("name", "").strip()
    birthday_str = request.form.get("birthday", "")

    # 占い結果のリスト(int型)
    results_table = [5, 1, 3, 2, 4]

    # 占い結果に対応するメッセージ
    messages = {
        5: "perfect!!宝くじが当たるような完璧な1日になるでしょう!!",
        4: "wonderful!!信号に1つも引っかからないような素晴らしい1日になるでしょう!!",
        3: "nice!!道端で100円を拾うような良い1日になるでしょう!!",
        2: "not bad!!晴れのち雨って感じの1日になるでしょう!!",
        1: "too bad!!何をしてもうまくいかないので家から一歩も出ないような1日になるでしょう!!"
    }

    # 名前または生年月日が未入力の場合(3条件のうちの2つ)
    if not name or not birthday_str:
        uranai_rank = 1 # 入力不備の時は占い結果の番号は1とする
        result_message = "入力不備で占えませんでした"

    else:
        try: # エラーに備えてtry-expectで囲む
            # 現在日付を整数に変換
            today_int = int(datetime.now().strftime("%Y%m%d"))

            # 生年月日を整数に変換
            birth_date = datetime.strptime(birthday_str, "%Y-%m-%d")
            birth_int = int(birth_date.strftime("%Y%m%d"))

            # 占い結果を計算
            diff = abs(today_int - birth_int)
            index = (diff * len(name)) % 5
            uranai_rank = results_table[index] # 計算した数字を結果に反映させる

            # 上で出した結果に対応するメッセージを取得
            result_message = messages[uranai_rank]

        except ValueError:
            # 生年月日が日付に変換できない場合(3条件のうちの残りの1つ)
            uranai_rank = 1 # 入力不備の時は占い結果の番号は1とする
            result_message = "入力不備で占えませんでした"

    return render_template('uranai_play.html',
                            uranai_rank=uranai_rank,
                            result_message=result_message)

if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True) # webアプリ用サーバの起動。localhost:8888でアクセス可能。