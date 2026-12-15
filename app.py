import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

ten = ["Trần Quang Minh", "Nguyễn Huỳnh Mạnh Hùng", "Nguyễn Ngọc Phương Uyên", "Nhan Phúc Vinh", "Nguyễn Thị Hà",
       "Hà Anh Tuấn", "Võ Hai Khang", "Huỳnh Lan Ngọc", "Võ Trường Giang", "Nguyễn Hoàng Long"]
chuyencan = [6, 7, 10, 10, 9, 8, 8, 5, 10, 9]
giuaky = [10, 9, 10, 10, 8, 7, 7, 9, 8, 9]
cuoiky = [10, 4, 10, 9, 9, 7, 8, 7, 1, 9]

data = {"Họ và tên": ten, "Điểm chuyên cần": chuyencan, "Điểm giữa kỳ": giuaky, "Điểm cuối kỳ": cuoiky}
df = pd.DataFrame(data)
df.index = range(1, 11)

df["Tong_ket"] = (0.2 * df["Điểm chuyên cần"] + 0.3 * df["Điểm giữa kỳ"] + 0.5 * df["Điểm cuối kỳ"]).round(2)

def xeploai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xeploai)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.subheader("Bảng điểm sinh viên")
st.dataframe(df)

st.subheader("Thống kê")
diemtk = df["Tong_ket"]
st.write("Điểm trung bình của lớp:", round(diemtk.mean(), 2))

st.write("Sinh viên có điểm tổng kết cao nhất:")
st.dataframe(df[df["Tong_ket"] == diemtk.max()])

st.write("Sinh viên có điểm tổng kết thấp nhất:")
st.dataframe(df[df["Tong_ket"] == diemtk.min()])

st.write("Số sinh viên đạt:", (diemtk >= 5).sum())

st.subheader("Tra cứu điểm sinh viên")
chon = st.selectbox("Chọn sinh viên:", df["Họ và tên"])
sv = df[df["Họ và tên"] == chon].iloc[0]
st.write("Điểm chuyên cần:", sv["Điểm chuyên cần"])
st.write("Điểm giữa kỳ:", sv["Điểm giữa kỳ"])
st.write("Điểm cuối kỳ:", sv["Điểm cuối kỳ"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Họ và tên"], df["Tong_ket"])
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Tên sinh viên")
fig.tight_layout()
st.pyplot(fig)

st.caption("Người tạo: Nguyễn Ngọc Phương Uyên - MSSV: 051308001307")
