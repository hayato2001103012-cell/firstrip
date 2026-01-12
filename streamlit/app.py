import streamlit as st
import pandas as pd
import joblib

# 1. タイトル
st.title('🏠 AI家賃予測アプリ')
st.write('条件を入力すると、AIが家賃をズバリ予測します！')

# 2. 保存したモデルを読み込む
# (ファイルがないとエラーになるので、try-exceptで優しくしています)
try:
    model = joblib.load('house_rent_model.pkl')
except:
    st.error('モデルファイル (house_rent_model.pkl) が見つかりません💦 app.pyと同じ場所に置いてください〜')
    st.stop()

# 3. ユーザーからの入力を受け取る（サイドバー推奨）
st.sidebar.header('物件の条件を入れてね')

space = st.sidebar.number_input('広さ (m²)', min_value=10, max_value=200, value=30)
age = st.sidebar.number_input('築年数 (年)', min_value=0, max_value=100, value=10)
station = st.sidebar.number_input('駅徒歩 (分)', min_value=1, max_value=60, value=10)

# 4. 「予測する」ボタンが押されたら動く
if st.button('家賃を予測する！'):
    # AIに入力するためのデータ表を作る（学習時と同じ列名にするのがコツ！）
    input_data = pd.DataFrame({
        '広さ': [space],
        '築年数': [age],
        '駅徒歩分': [station]
    })
    
    # 予測を実行
    prediction = model.predict(input_data)
    
    # 結果を取り出す（リストの中身を取り出す）
    rent_price = prediction[0]
    if rent_price < 0:
        # マイナスになったらエラーメッセージを出す
        st.error('予測不可能でした💦（条件が極端すぎて計算できませんでした）')
    else:
        # プラス（正常）なら結果を表示する
        st.success(f'この物件の家賃は... **{rent_price:.1f} 万円** です！')
    # おまけ：詳細情報
    st.write('---')
    st.write('### 🔍 AIの思考メモ')
    st.write(f'入力された条件：広さ{space}㎡, 築{age}年, 駅徒歩{station}分')
    st.write('AIは「広ければ高い」「古いと安い」などのルールを学習済みです。')


