from lxml import etree

# xpath解析
# 本地文件
# etree.parse
tree = etree.parse()
# parse里面放本地html文件的路径
tree.xpath()
# 获取xpath路径
# 路径查询
# /表示儿子
# //表示儿子以及子子孙孙


# 谓词查询
tree.xpath('//ul/li[@id]/text()')
# 查找ul下有id的li儿子的内容
tree.xpath('//ul/li[@id="l1"]/text()')
# 查找到id为l1的li标签的class的属性值
tree.xpath('//ul/li[@id="l1"]/@class')


# 模糊查询
tree.xpath('//ul/li[contains(@id,"i")]/text()')
# 查找ul中id包含‘l’的li标签的内容
tree.xpath('//ul/li[starts-with(@id,"i")]/text()')
# 查找ul中id以‘l’为开头的li标签的内容

# 服务器响应的数据
# etree.HTML()