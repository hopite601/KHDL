import json
from pathlib import Path
nb = {
    "cells": [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# IT4142 - Khoa học dữ liệu (Data Science)\n",
                "\n",
                "Bài tập học thử theo nội dung slide \"Tổng quan về Khoa học dữ liệu\".\n",
                "\n",
                "**Nội dung chính:**\n",
                "- Tổng quan và mục tiêu Khoa học dữ liệu\n",
                "- Thu thập, tiền xử lý, làm sạch dữ liệu\n",
                "- Phân tích, khám phá và trực quan hoá dữ liệu\n",
                "- Học máy và đánh giá kết quả\n",
                "- Ứng dụng và ví dụ thực tế\n"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## Mục tiêu học thử\n",
                "1. Làm quen với quy trình khoa học dữ liệu.\n",
                "2. Thực hành EDA (Khám phá dữ liệu).\n",
                "3. Tạo biểu đồ đơn giản và xây dựng mô hình hồi quy.\n"
            ]
        },
        {
            "cell_type": "code",
            "metadata": {},
            "execution_count": None,
            "outputs": [],
            "source": [
                "import pandas as pd  # thư viện xử lý dữ liệu\n",
                "import seaborn as sns  # thư viện trực quan hóa dữ liệu\n",
                "import matplotlib.pyplot as plt  # thư viện vẽ biểu đồ\n",
                "from sklearn.linear_model import LinearRegression  # mô hình hồi quy tuyến tính\n",
                "from sklearn.model_selection import train_test_split  # chia dữ liệu train/test\n",
                "\n",
                "sns.set_theme(style='whitegrid')  # chọn giao diện biểu đồ\n",
                "\n",
                "# Tải bộ dữ liệu mẫu từ seaborn\n",
                "tips = sns.load_dataset('tips')  # dữ liệu mẫu về tiền boa trong nhà hàng\n",
                "print('Dữ liệu mẫu:', tips.shape)  # in kích thước dữ liệu\n",
                "tips.head()  # hiển thị 5 dòng đầu tiên\n"
            ]
        },
        {
            "cell_type": "code",
            "metadata": {},
            "execution_count": None,
            "outputs": [],
            "source": [
                "# Hiển thị thông tin dữ liệu và kiểu từng cột\n",
                "print(tips.info())\n",
                "# Thống kê mô tả cho toàn bộ dữ liệu\n",
                "tips.describe(include='all')\n"
            ]
        },
        {
            "cell_type": "code",
            "metadata": {},
            "execution_count": None,
            "outputs": [],
            "source": [
                "# Vẽ biểu đồ phân bố của cột total_bill\n",
                "plt.figure(figsize=(8, 4))\n",
                "sns.histplot(tips['total_bill'], bins=20, kde=True)\n",
                "plt.title('Phân bố Total Bill')\n",
                "plt.show()  # hiển thị biểu đồ\n",
                "\n",
                "# Vẽ biểu đồ scatter thể hiện quan hệ tip và total_bill\n",
                "plt.figure(figsize=(8, 5))\n",
                "sns.scatterplot(x='total_bill', y='tip', hue='time', data=tips)\n",
                "plt.title('Tip theo Total Bill')\n",
                "plt.show()\n"
            ]
        },
        {
            "cell_type": "code",
            "metadata": {},
            "execution_count": None,
            "outputs": [],
            "source": [
                "# Mô hình hồi quy đơn giản: dự đoán tip từ total_bill\n",
                "X = tips[['total_bill']]  # biến độc lập\n",
                "y = tips['tip']  # biến mục tiêu\n",
                "# Chia dữ liệu thành tập huấn luyện và tập kiểm tra\n",
                "X_train, X_test, y_train, y_test = train_test_split(\n",
                "    X, y, test_size=0.25, random_state=42\n",
                ")\n",
                "model = LinearRegression()  # tạo mô hình hồi quy tuyến tính\n",
                "model.fit(X_train, y_train)  # huấn luyện mô hình\n",
                "score = model.score(X_test, y_test)  # đánh giá R^2 trên tập kiểm tra\n",
                "print(f'R^2 test: {score:.3f}')\n",
                "print('Hệ số (coef):', model.coef_)  # hệ số góc\n",
                "print('Hằng số (intercept):', model.intercept_)  # hệ số chệch\n"
            ]
        }
    ],
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 5
}

path = Path(r'C:/Users/DELL/OneDrive - Hanoi University of Science and Technology/baby_baothy/Desktop/KHDL/notebooks/IT4142_overview.ipynb')
path.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding='utf-8')
print('notebook written')
