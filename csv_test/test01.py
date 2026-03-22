import csv

# 文件路径
file_path = 'examples.csv'

# 要写入的行和列的索引
row_index = 0
column_index = 0

# 要写入的值
cell_value = 'Hello, CSV!'

# 打开文件，使用newline=''以避免空行
with open(file_path, 'r', newline='') as file:
    # 读取CSV文件
    csv_reader = csv.reader(file)
    data = list(csv_reader)

        # 更新特定单元格的值
    data[6][0] = cell_value
        # 写入更新后的数据回到文件
    with open(file_path, 'w', newline='') as file:
            # 创建CSV写入对象
        csv_writer = csv.writer(file)
            # 写入数据
        csv_writer.writerows(data)
    # print(f'值"{cell_value}"已成功写入到行{i + 1}，列{0 + 1}。')
