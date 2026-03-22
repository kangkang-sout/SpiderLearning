import jieba

# 精确模式分词
seg_list = jieba.cut("非常值得去的旅游和寓教于乐的景点！全国重点保护单位，是亲子旅游和爱国教育基地。景区门票价格合理，景区面积不大，但是内容很紧凑。", cut_all=False)
print( " ".join(seg_list))
seg_list = jieba.cut("非常值得去的旅游景点和爱国主义教育基地。是家庭亲子旅游和爱国主义教育的好去处。可以增长丰富的历史知识。秋高气爽来游玩更是舒服！", cut_all=False)
print( " ".join(seg_list))
seg_list = jieba.cut("价格便宜，气势宏伟，特意去看了一遍老虎厅，去看了看常荫槐和杨玉婷趋势的地方，不错价格便宜，气势宏伟，特意去看了一遍老虎厅，去看了看常荫槐和杨玉婷趋势的地方，不错", cut_all=False)
print( " ".join(seg_list))
seg_list = jieba.cut("值得一看。环境优美，交通方便，房屋建筑为民国前期的，设计建造中西结合，有一定的文物古迹价值，且有一定的爱国主义教育作用。", cut_all=False)
print( " ".join(seg_list))
seg_list = jieba.cut("张学良故居没觉得有什么特别，但想不到最有趣的是附带参观的，金融博物馆，前身是张作霖家族银行，一进门就是用仿真人重现了当年银行的场景，特别有惊喜，除了可以看到旧的历史之外，还可以看到世界各地的钱币，印钞的防伪技术等等，非常值得一看。", cut_all=False)
print( " ".join(seg_list))
seg_list = jieba.cut("很好的一次出行体验哦。老人孩子可以半价优惠，这个超赞！文物保护工作做的也是不错！", cut_all=False)
print( " ".join(seg_list))
seg_list = jieba.cut("张学良旧居 很值得一去 再张学良故居我感受到了历史的厚重与独特魅力建筑风格非常庄重而典雅 内部的陈设保存完好深入了解到了张学良先生生活轨迹和丰功成绩.", cut_all=False)
print( " ".join(seg_list))
seg_list = jieba.cut("古朴，展示真实，对了解东北民国时期的历史很有帮助，非常值得去。", cut_all=False)
print( " ".join(seg_list))
