import itchat

# 监听人的微信id 可以通过打印 reply_msg 找到
userNameId = '@wxid_ktw27gj4jb5'


# 监听接收到的文件信息
@itchat.msg_register(itchat.content.TEXT)
def reply_msg(msg):
    # 指定好友回复特定消息
    if msg['FromUserName'] == userNameId:
        print("收到：", msg.text)
        str = input("回复：")
        itchat.send(str, toUserName=userNameId)


if __name__ == '__main__':
    # 退出程序以后还暂存登录状态
    itchat.auto_login(hotReload=True)

    itchat.run()


