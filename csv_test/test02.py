import csv

# 文件路径
file_path = 'examples.csv'
# 新列的标题
new_column_header = 'attitude'
# 打开文件，使用newline=''以避免空行
with open(file_path, 'r', newline='') as file:
    # 读取CSV文件
    csv_reader = csv.reader(file)
    data = list(csv_reader)
# 在每一行的末尾添加空值
for row in data:
    row.append('')
# 在文件的第一行添加新列的标题
data[0].append(new_column_header)
# 写入更新后的数据回到文件
with open(file_path, 'w', newline='') as file:
    # 创建CSV写入对象
    csv_writer = csv.writer(file)
    # 写入数据
    csv_writer.writerows(data)

