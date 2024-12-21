---
title: Linux常用命令及工具技术(2) - 系统管理类
tags:
  - lsmod
  - lsblk
  - lsof
  - lsscsi
  - lspci
description: ' '
categories:
  - AI-X运维
  - Linux/Unix/开源技术
top_img: /img/defaultcover-top.jpeg
cover: /img/defaultcover-top.jpeg
abbrlink: a7de156e
date: 2024-11-27 22:01:44
swiper_index:
---
# 常用的linux系统管理命令

 - lsmod
Linux lsmod命令用于显示已经加载到内核中的模块的状态信息。执行lsmod命令后会列出所有已载入系统的模块。Linux操作系统的核心具有模块化的特性，应此在编译核心时，务须把全部的功能都放入核心。
 - lsof
Linux lsof命令用于查看你进程开打的文件，打开文件的进程，进程打开的端口(TCP、UDP)。找回/恢复删除的文件。是十分方便的系统监视工具，因为lsof命令需要访问核心内存和各种文件，所以需要root用户执行。
 - lspci
Linux lspci命令用于显示当前主机的所有PCI总线信息，以及所有已连接的PCI设备信息。
 - lsscsi
lsscsi命令来自英文词组“List SCSI”的缩写，其功能是用于列出SCSI设备及属性信息，SCSI全称为small computer system interface，是一种常用的小型计算机系统接口。lsscsi命令可以很方便地帮助管理员区分哪些是固态硬盘、哪些是SATA盘、哪些是FC盘。

 - lsblk
lsblk命令的英文是“list block”，即用于列出所有可用块设备的信息，而且还能显示他们之间的依赖关系，但是它不会列出RAM盘的信息。块设备有硬盘，闪存盘，CD-ROM等等。lsblk命令包含在util-linux-ng包中，现在该包改名为util-linux。

# 参考文献或转载相关：
