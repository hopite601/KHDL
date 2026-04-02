import json
from pathlib import Path

notebook_path = Path(r'C:/Users/DELL/OneDrive - Hanoi University of Science and Technology/baby_baothy/Desktop/KHDL/notebooks/IT4142_overview.ipynb')
with notebook_path.open('r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb.get('cells', []):
    if cell.get('cell_type') != 'code':
        continue
    source = ''.join(cell.get('source', []))
    if 'import pandas as pd' in source:
        cell['source'] = [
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
            "tips.head()  # hiển thị 5 dòng đầu tiên\n",
        ]
    elif 'tips.info()' in source:
        cell['source'] = [
            "# Hiển thị thông tin dữ liệu và kiểu từng cột\n",
            "print(tips.info())\n",
            "# Thống kê mô tả cho toàn bộ dữ liệu\n",
            "tips.describe(include='all')\n",
        ]
    elif 'sns.histplot' in source:
        cell['source'] = [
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
            "plt.show()\n",
        ]
    elif 'LinearRegression(' in source:
        cell['source'] = [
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
            "print('Hằng số (intercept):', model.intercept_)  # hệ số chệch\n",
        ]

with notebook_path.open('w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)
print('notebook patched')
