---
title: MacOS下安装Hexo的图形化文章管理工具
date: 2024-11-05 20:10:50
categories:
  - AI-X开发
  - 前端/浏览器技术
top_img: /img/background.jpg
cover: /img/cover-HEXON-LOGO.png
tags:
  - AI-X开发
  - Hexo技术
---

#Hexon是针对Hexo的一款图形化界面和文章管理工具


## 介绍
你在使用hexo写文章的时候是不是还在
hexo new
hexo g
hexo d
这样写文章不仅效率慢而且管理起来也不方便，所以可以试一试工具Hexon

Hexon是一个带有git的hexo图形化界面，可以运行命令和管理内容
这是它的github链接
https://github/gethexon/hexon

## 部署
如果你的电脑上安装有git（既然都用hexo了，应该都有吧）
我们可以直接
git clone https://github.com/gethexon/hexon.git

进入hexon目录，然后执行命令
pnpm install
pnpm run setup
如果没有pnpm命令，则需要使用brew install pnpm
等待安装完成显示以下信息
⚙ Check version
Current Version: 0.12.8
⚙ Configuration
[storage-service][2024-10-30 07:36:56.132] init storage service with root: /Users/macbook/hexon/hexon/server/data
? Which port do you like Hexon running at? 5777
? Your hexo blog path? Absolute or relative path to hexon. 
我们一次输入端口，hexo的博客路径，以及创建用户名和密码
然后我们再次输入
pnpm start
即可打开hexo的界面

## 使用
打开地址后我们便可以看到登录界面
然后输入我们之前设置好的用户名和密码，然后我们就可以进入主页了
这里我们可以新建管理文章和页面等等
不仅如此我们还可以在这里写文章，连md编辑器都省了
## END