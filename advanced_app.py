
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Professional Coffee Shop Dashboard", page_icon="☕", layout="wide")

st.title("☕ Kofe Shop Konsalting Dashboardi")
st.caption("Narxlash • Break-even • Foyda • Investitsiya • Ssenariylar")

st.sidebar.header("Biznes ma'lumotlari")

investitsiya = st.sidebar.number_input("Boshlang'ich investitsiya (so'm)", 0, value=150_000_000)
ijara = st.sidebar.number_input("Ijara", 0, value=8_000_000)
maosh = st.sidebar.number_input("Maoshlar", 0, value=20_000_000)
kommunal = st.sidebar.number_input("Kommunal", 0, value=2_000_000)
marketing = st.sidebar.number_input("Marketing", 0, value=3_000_000)
boshqa = st.sidebar.number_input("Boshqa xarajatlar", 0, value=2_000_000)

fixed = ijara + maosh + kommunal + marketing + boshqa

st.header("Mahsulotlar")

n = st.number_input("Mahsulotlar soni", min_value=1, max_value=50, value=5)

rows = []
for i in range(int(n)):
    c1,c2,c3,c4 = st.columns(4)
    with c1:
        nom = st.text_input("Nomi", value=f"Mahsulot {i+1}", key=f"n{i}")
    with c2:
        tannarx = st.number_input("Tannarx", min_value=0, value=12000, key=f"t{i}")
    with c3:
        narx = st.number_input("Narx", min_value=0, value=28000, key=f"p{i}")
    with c4:
        sotuv = st.number_input("Oylik sotuv", min_value=0, value=300, key=f"s{i}")
    rows.append([nom,tannarx,narx,sotuv])

if st.button("📊 HISOBLASH", use_container_width=True):

    data = []
    revenue = 0
    variable = 0
    units = 0

    for nom,tan,narx,sotuv in rows:
        rev = narx*sotuv
        cost = tan*sotuv
        profit = rev-cost

        revenue += rev
        variable += cost
        units += sotuv

        rec_price = round(tan/0.30) if tan else 0

        data.append([nom,tan,narx,sotuv,profit,rec_price])

    gross = revenue-variable
    net = gross-fixed

    margin = (net/revenue*100) if revenue else 0

    avg_price = revenue/units if units else 0
    avg_cost = variable/units if units else 0
    contribution = avg_price-avg_cost

    breakeven = fixed/contribution if contribution>0 else 0
    daily_needed = breakeven/30 if breakeven else 0

    payback = investitsiya/net if net>0 else None

    k1,k2,k3,k4 = st.columns(4)

    k1.metric("Jami tushum", f"{revenue:,.0f}")
    k2.metric("Sof foyda", f"{net:,.0f}")
    k3.metric("Foyda marjasi", f"{margin:.1f}%")
    k4.metric("Break-even", f"{breakeven:,.0f}")

    st.divider()

    st.write(f"**Kunlik kerakli sotuv:** {daily_needed:.1f} dona")
    if payback:
        st.write(f"**Investitsiya qoplanishi:** {payback:.1f} oy")
    else:
        st.error("Foyda manfiy. Investitsiya qoplanmaydi.")

    df = pd.DataFrame(data, columns=[
        "Mahsulot","Tannarx","Narx","Oylik sotuv","Oylik foyda","Tavsiya narx"
    ])

    st.subheader("Mahsulotlar tahlili")
    st.dataframe(df, use_container_width=True)

    st.bar_chart(df.set_index("Mahsulot")["Oylik foyda"])

    st.subheader("Ssenariy tahlili")

    scenarios = pd.DataFrame({
        "Ssenariy":["Yomon","Asosiy","Yaxshi"],
        "Sotuv koeff.":[0.8,1.0,1.2]
    })

    result=[]
    for _,r in scenarios.iterrows():
        rev = revenue*r["Sotuv koeff."]
        var = variable*r["Sotuv koeff."]
        np = rev-var-fixed
        result.append([r["Ssenariy"], round(np)])

    sdf = pd.DataFrame(result, columns=["Ssenariy","Sof foyda"])
    st.dataframe(sdf, use_container_width=True)
    st.bar_chart(sdf.set_index("Ssenariy"))
