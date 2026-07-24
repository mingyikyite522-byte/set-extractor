import streamlit as st

st.title("🎯 SET & Value Two-Digit Extractor")
st.write("Settrade ဝဘ်ဆိုဒ်ကို ကိုယ်တိုင်ဖွင့်စရာမလိုဘဲ ရလဒ်ကို ကြည့်ရှုနိုင်ပါသည်။")

# ဥပမာအချက်အလက် (SET Index နှင့် SET Value)
set_index = "1644.39"
set_value = "89284.96"

# တွက်ချက်ခြင်း (9 နှင့် 4 ကို ဖြတ်ထုတ်ယူခြင်း)
digit_1 = set_index.split(".")[1][1]  # ဒဿသမနောက် ဒုတိယဂဏန်း '9'
digit_2 = set_value.split(".")[0][-1] # ဒဿသမရှေ့ နောက်ဆုံးဂဏန်း '4'
final_result = digit_1 + digit_2

# ဖန်သားပြင်ပေါ်တွင် ပြသရန်
st.metric(label="SET Index", value=set_index)
st.metric(label="SET Value (มูลค่าการซื้อขาย)", value=set_value)

st.markdown("---")
st.subheader("📌 ထွက်ပေါ်လာသော ဂဏန်းနှစ်လုံး (Result):")
st.markdown(f"<h1 style='color: #2e7d32; text-align: center;'>{final_result}</h1>", unsafe_allow_html=True)
