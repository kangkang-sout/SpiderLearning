import csv

# 读取第一个文件的内容
with open('沈阳故宫景点数据3.csv', 'r', newline='',encoding='utf-8') as file1:
    reader = csv.reader(file1)
    data_to_append = list(reader)

# 追加到第二个文件
with open('沈阳故宫景点数据.csv', 'a', newline='',encoding='utf-8') as file2:
    writer = csv.writer(file2)
    writer.writerows(data_to_append)

print("数据已成功追加到 file2.csv 中")
