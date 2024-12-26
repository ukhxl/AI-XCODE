---
title: 自动化运维工具-Ansible技术
date: 2024-12-26T16:16:29+00:00
tags:
  - Linux
  - Unix
  - ssh
  - 自动化运维
  - Ansible
description: ' '
categories:
  - AI-X运维
  - Linux/Unix/开源技术
swiper_index: 
sticky: 
top_img: /img/defaultcover-top.jpeg
cover: /img/defaultcover-top.jpeg
---

# Ansible动化运维工具

Ansible是新出现的自动化运维工具，基于Python开发，集合了众多运维工具（puppet、chef、func、fabric）的优点，实现了批量系统配置、批量程序部署、批量运行命令等功能。
　　ansible是基于 paramiko 开发的,并且基于模块化工作，本身没有批量部署的能力。真正具有批量部署的是ansible所运行的模块，ansible只是提供一种框架。ansible不需要在远程主机上安装client/agents，因为它们是基于ssh来和远程主机通讯的。ansible目前已经已经被**红帽官方收购**，是自动化运维工具中大家认可度最高的，并且上手容易，学习简单。是每位运维工程师必须掌握的技能之一。

# Ansible的架构图
![alt text](自动化运维工具-Ansible技术/Ansible-auto.png)

 - Host inventory：主机清单，可以去操纵哪些机器，包括端口、密码、ip等
 - Playbooks：剧本，通知主机清单中的电脑应该做什么，执行什么命令
 - Core Modules：核心模块，主要操作是通过调用核心模块来完成管理任务。
 - Custom Modules：自定义模块，完成核心模块无法完成的功能，支持多种语言。
 - Plugins：插件
 - ConnectionPlugins：连接插件，Ansible和Host通信使用


# Ansible执行流程

ansible有两种执行模式:
**1.adhoc (点对点模式)**
使用单个模块，支持批量执行单条命令。ad-hoc 命令是一种可以快速输入的命令，而且不需要保存起来的命令。就相当于bash中的一句话shell。

**2.playbook(剧本模式)**
是Ansible主要管理方式，也是Ansible功能强大的关键所在。playbook通过多个task集合完成一类功能，如Web服务的安装部署、数据库服务器的批量备份等。可以简单地把playbook理解为通过组合多条ad-hoc操作的配置文件。
![alt text](自动化运维工具-Ansible技术/Ansible-playbook.png)

简单理解就是Ansible在运行时， 首先读取ansible.cfg中的配置， 根据规则获取Inventory中的管理主机列表， 并行的在这些主机中执行配置的任务， 最后等待执行返回的结果。

1.加载自己的配置文件，默认/etc/ansible/ansible.cfg；
2.查找对应的主机配置文件，找到要执行的主机或者组；
3.加载自己对应的模块文件，如 command；
4.通过ansible将模块或命令生成对应的临时py文件(python脚本),并将该文件传输至远程服务器；
5.对应执行用户的家目录的.ansible/tmp/XXX/XXX.PY文件；
6.给文件 +x 执行权限；
7.执行并返回结果； 删除临时py文件，sleep 0退出；

# 安装Ansible
```
[root@banlancer-keepalived-2 .ssh]# yum install epel-release -y
[root@banlancer-keepalived-2 .ssh]# yum install ansible -y
```
安装目录如下(yum安装)：
　　配置文件目录：/etc/ansible/
　　执行文件目录：/usr/bin/
　　Lib库依赖目录：/usr/lib/pythonX.X/site-packages/ansible/
　　Help文档目录：/usr/share/doc/ansible-X.X.X/
　　Man文档目录：/usr/share/man/man1/

# Ansible配置文件
```
	inventory = /etc/ansible/hosts		#这个参数表示资源清单inventory文件的位置
	library = /usr/share/ansible		#指向存放Ansible模块的目录，支持多个目录方式，只要用冒号（：）隔开就可以
	forks = 5		#并发连接数，默认为5
	sudo_user = root		#设置默认执行命令的用户
	remote_port = 22		#指定连接被管节点的管理端口，默认为22端口，建议修改，能够更加安全
	host_key_checking = False		#设置是否检查SSH主机的密钥，值为True/False。关闭后第一次连接不会提示配置实例
	timeout = 60		#设置SSH连接的超时时间，单位为秒
	log_path = /var/log/ansible.log		#指定一个存储ansible日志的文件（默认不记录日志）
```
Host inventory：
```
1、 直接指明主机地址或主机名：
	## green.example.com#
	# blue.example.com#
	# 192.168.100.1
	# 192.168.100.10
2、 定义一个主机组[组名]把地址或主机名加进去
	[mysql_test]
	192.168.253.159
	192.168.253.160
	192.168.253.153
```
# Ansible命令集
    /usr/bin/ansible　　Ansibe AD-Hoc 临时命令执行工具，常用于临时命令的执行
    /usr/bin/ansible-doc 　　Ansible 模块功能查看工具
    /usr/bin/ansible-galaxy　　下载/上传优秀代码或Roles模块 的官网平台，基于网络的
    /usr/bin/ansible-playbook　　Ansible 定制自动化的任务集编排工具
    /usr/bin/ansible-pull　　Ansible远程执行命令的工具，拉取配置而非推送配置（使用较少，海量机器时使用，对运维的架构能力要求较高）
    /usr/bin/ansible-vault　　Ansible 文件加密工具
    /usr/bin/ansible-console　　Ansible基于Linux Consoble界面可与用户交互的命令执行工具

其中，我们比较常用的是`/usr/bin/ansible`和`/usr/bin/ansible-playbook`。
ansible-doc 命令常用于获取模块信息及其使用帮助，一般用法如下：
```
ansible-doc -l #获取全部模块的信息
ansible-doc -s MOD_NAME #获取指定模块的使用帮助
```
# Ansible命令参数
```
-a MODULE_ARGS　　　#模块的参数，如果执行默认COMMAND的模块，即是命令参数，如： “date”，“pwd”等等
-k，--ask-pass #ask for SSH password。登录密码，提示输入SSH密码而不是假设基于密钥的验证
--ask-su-pass #ask for su password。su切换密码
-K，--ask-sudo-pass #ask for sudo password。提示密码使用sudo，sudo表示提权操作
--ask-vault-pass #ask for vault password。假设我们设定了加密的密码，则用该选项进行访问
-B SECONDS #后台运行超时时间
-C #模拟运行环境并进行预运行，可以进行查错测试
-c CONNECTION #连接类型使用
-f FORKS #并行任务数，默认为5
-i INVENTORY #指定主机清单的路径，默认为/etc/ansible/hosts
--list-hosts #查看有哪些主机组
-m MODULE_NAME #执行模块的名字，默认使用 command 模块，所以如果是只执行单一命令可以不用 -m参数
-o #压缩输出，尝试将所有结果在一行输出，一般针对收集工具使用
-S #用 su 命令
-R SU_USER #指定 su 的用户，默认为 root 用户
-s #用 sudo 命令
-U SUDO_USER #指定 sudo 到哪个用户，默认为 root 用户
-T TIMEOUT #指定 ssh 默认超时时间，默认为10s，也可在配置文件中修改
-u REMOTE_USER #远程用户，默认为 root 用户
-v #查看详细信息，同时支持-vvv，-vvvv可查看更详细信息
```
但是ansibile的使用需要配置ssh免密通道。

# Ansible常用模块

**1.主机连通性测试模块**
我们使用ansible web -m ping命令来进行主机连通性测试，效果如下：
```
[root@server ~]# ansible web -m ping
192.168.37.122 | SUCCESS => {
    "changed": false, 
    "ping": "pong"
}
192.168.37.133 | SUCCESS => {
    "changed": false, 
    "ping": "pong"
}
```
这样就说明我们的主机是连通状态的。接下来的操作才可以正常进行。

**2.copy模块 复制文件到每台机器上**
```
[root@banlancer-keepalived-2 ~]# ansible all -m copy -a 'src=/root/hello.sh dest=/root'
192.168.63.152 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/libexec/platform-python"
    },
    "changed": false,
    "checksum": "0b43a3b563225b6e5e9b6067fa956a1a341da768",
    "dest": "/root/hello.sh",
    "gid": 0,
    "group": "root",
    "mode": "0644",
    "owner": "root",
    "path": "/root/hello.sh",
    "size": 90,
    "state": "file",
    "uid": 0
}
```
**3.script模块：拿到node执行 最重要**
```
[root@banlancer-keepalived-2 ~]# ansible all -m script -a '~/echo.sh'
192.168.63.152 | CHANGED => {
    "changed": true,
    "rc": 0,
    "stderr": "Shared connection to 192.168.63.152 closed.\r\n",
    "stderr_lines": [
        "Shared connection to 192.168.63.152 closed."
    ],
    "stdout": "helloworld\r\n",
    "stdout_lines": [
        "helloworld"
    ]
}
```
**4.fetch模块： 从节点拉取文件**
name: Fetch files from remote nodes
名称：从远程节点获取文件
```
[root@manager149 ansible]# ansible all -m fetch -a 'src=/etc/passwd dest=/lianxi'
```
**5.command、shell模块： 执行命令**

shell比command模块更好 能够识别管道符号
command只能执行裸命令，至于管道之类的功能不支持
command：
```
[root@manager149 lianxi]# ansible all -m command -a 'ip a|grep ens33'
192.168.63.152 | FAILED | rc=1 >>
Object "a|grep" is unknown, try "ip help".non-zero return code
```
shell：
```
[root@manager149 lianxi]# ansible all -m shell -a 'ip a|grep ens33'
192.168.63.152 | CHANGED | rc=0 >>
2: ens33: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc fq_codel state UP group default qlen 1000
    inet 192.168.63.152/24 brd 192.168.63.255 scope global dynamic noprefixroute ens33
    inet 192.168.63.188/32 scope global ens33
    inet 192.168.63.199/32 scope global ens33
```
**6.file模块 建文件和文件夹**
shell模块也可以用来建立，但是有warning
```
[root@manager149 lianxi]# ansible all -m shell -a 'touch ~/feng.txt'
[WARNING]: Consider using the file module with state=touch rather than running 'touch'.  If you need to use command
because file is insufficient you can add 'warn: false' to this command task or set 'command_warnings=False' in ansible.cfg
to get rid of this message.
192.168.63.152 | CHANGED | rc=0 >>
```
file：
```
[root@manager149 lianxi]# ansible all -m file -a 'path=~/xyy.txt state=touch'
192.168.63.152 | CHANGED => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/libexec/platform-python"
    },
    "changed": true,
    "dest": "/root/xyy.txt",
    "gid": 0,
    "group": "root",
    "mode": "0644",
    "owner": "root",
    "size": 0,
    "state": "file",
    "uid": 0
}
```
**7.service模块 用来操作服务的 可以启动终止和重启**
```
root@manager149 lianxi]# ansible all -m service -a 'name=sshd state=restarted enabled=true'
```
**8.yum模块 安装或者卸载软件**
```
[root@manager149 lianxi]# ansible all -m yum -a 'name=net-tools state=installed'
192.168.63.152 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/libexec/platform-python"
    },
    "changed": false,
    "msg": "Nothing to do",
    "rc": 0,
    "results": []
}
```
**9.user模块 新建用户**
```
[root@server ~]# ansible all -m user -a 'name=keer uid=11111'
```
**10.corn模块**
```
[root@manager149 lianxi]# ansible all -m cron -a "minute=1 hour=*/1 job='bash ~/create_file.sh' name=create_file"
192.168.63.152 | CHANGED => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/libexec/platform-python"
    },
    "changed": true,
    "envs": [],
    "jobs": [
        "create_file"
    ]
}
```

# 参考文献或转载相关：
原文链接：https://blog.csdn.net/m0_55724788/article/details/123971976