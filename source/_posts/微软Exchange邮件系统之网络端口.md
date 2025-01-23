---
title: 微软Exchange邮件系统之网络端口
tags:
  - Exchange
  - 邮件系统
description: ' '
categories:
  - AI-X运维
  - 微软技术/终端技术
top_img: /img/cover-exchange.png
cover: /img/cover-exchange-cover.png
abbrlink: ed677407
date: 2024-12-03 21:14:15
swiper_index:
sticky:
---
# Exchange DAG集群中，邮件服务器之间的通信端口

## RPC通信（复制和集群管理）:
TCP 135 (Dynamic RPC Ports)
DAG使用RPC进行集群和服务管理，通常动态分配高位端口（49152-65535）。

## File Share Witness访问:
TCP 445 (SMB)
DAG节点需要通过SMB协议访问文件共享见证服务器。

## Cluster管理（用于Windows群集）:
TCP 3343
Windows群集中的心跳和通信端口。

## Cluster数据库端口:
UDP 3343
用于群集节点间的仲裁消息。

## DAG服务器之间通信的必要端口：
Replication Service (Log Shipping and Seeding):
TCP 64327 (默认)
此端口用于复制服务的日志传输和种子处理。

在配置网络时，请在每台服务器的防火墙或网络设备中开放上述端口，确保DAG复制、日志传输和群集管理可以正常工作。

![alt text](微软Exchange邮件系统之网络端口/EXC_Ports.png)

# 参考文献或转载相关：
