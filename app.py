import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

data = {"Họ và tên": ["Nguyễn Văn An", "Trần Thị Bình", "Lê Minh Chi", "Phạm Quốc Dũng", "Võ Thị Hà", "Đặng Ngọc Lan", "Hoàng Gia Minh", "Bùi Đức Nam", "Phan Thanh Phúc", "Ngô Thu Trang"],
        "Điểm chuyên cần": [5, 5, 6, 6, 7, 7, 8, 8, 9, 9],
        "Điểm giữa kỳ": [7, 8, 9, 7, 8, 9, 7, 8, 9, 10],
        "Điểm cuối kỳ": [3, 4, 5, 6, 7, 8, 9, 10, 8.5, 9.5]}
df = pd.DataFrame(data)
df["Điểm tổng kết"] = (df["Điểm chuyên cần"] * 0.2 + df["Điểm giữa kỳ"] * 0.3 + df["Điểm cuối kỳ"] * 0.5)
def Xếp_loại(Điểm):
    if Điểm >= 8.5:
        return "Giỏi"
    elif Điểm >= 7:
        return "Khá"
    elif Điểm >= 5:
        return "Trung bình"
    else:
        return "Yếu"
df["Xếp loại"] = df["Điểm tổng kết"].apply(Xếp_loại)

st.title("Ứng dụng quản lý điểm sinh viên")
st.dataframe(df)

fig, ax = plt.subplots()
ax.bar(df["Họ và tên"], df["Điểm tổng kết"])
plt.xticks(rotation=45)
st.pyplot(fig)

st.caption("Họ và tên người tạo ứng dụng: Nguyễn Hà Anh")
st.caption("MSSV: 049308006467")
