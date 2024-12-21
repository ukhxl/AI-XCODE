---
title: Kali Linux攻防技术
tags:
  - Kali Linux
  - 攻防演练
  - DDoS
  - CC攻击
description: >-
  这篇文章介绍了 Kali Linux 的攻防技术，包括网络攻击手段和社会工程学攻击。网络攻击手段有 DDos 攻击、CC 攻击、ARP
  欺骗等。社会工程学攻击工具集（setoolkit）包括钓鱼网站、二维码、钓鱼邮件、远程木马等。文章还提到了 DDoS 攻击，这是一种流量很大的攻击，可以伪造
  IP 地址。而 CC 攻击则是一种流量不大，但真实的 IP 地址攻击，主要针对网页，消耗服务器的 CPU 资源。
categories:
  - AI-X安全
  - 攻防演练
top_img: /img/background.jpg
cover: /img/cover-kali.png
abbrlink: 828c82db
date: 2024-11-20 00:38:10
swiper_index:
---
# Kali网络攻击手段

## DDos攻击&DoS攻击
DDoS攻击可以分为流量攻击和资源耗尽攻击两类。
 - 流量攻击通过发送大量的无效或高流量的数据包来拥塞带宽或网络资源；
 - 资源耗尽攻击则通过占用目标系统资源（如CPU、内存、连接数等）来达到拒绝服务的目的。  

DDOS攻击（流量很大，伪造IP）
通常是网络层和传输层，攻击对象是IP，涉及协议主要是IP，UDP和TCP，通常消耗的是网络带宽

![alt text](<Kali Linux攻防技术/DoS-DDoS.jpeg>)

## CC攻击
CC攻击（流量不大，真实IP）
通常是应用层攻击，攻击对象是网页，涉及的协议主要是HTTP，HTTPS，消耗的是服务器的CPU资源（通过请求大量调用CPU的资源，例如查询数据库）
## ARP欺骗

# Kali社会工程学攻击（setoolkit）

## 钓鱼网站
## 二维码
## 钓鱼邮件
## 远程木马

<p align=center>持续完善中</p>