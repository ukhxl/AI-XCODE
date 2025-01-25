---
title: VxLAN网络分段虚拟化隧道技术
tags:
  - VxLAN
  - VTEP
  - 网络虚拟化
  - 隧道
  - VPN
  - MAC-in-UDP
description: >-
  这篇文章介绍了 VXLAN 网络分段虚拟化隧道技术。VXLAN 是一种网络虚拟化技术，用于解决传统 VLAN 在大规模数据中心中的扩展性问题。它通过在 L3
  网络上建立 L2 隧道，将以太网帧封装在 UDP 报文中进行传输，这种封装方式被称为 MAC-in-UDP。VXLAN 隧道的起点和终点设备负责封装和解封
  VXLAN 报文。此外，VXLAN 使用 24 比特的网络标识符，理论上可支持多达 16M 的 VXLAN 段。
categories: 
 - AI-X运维
 - 安全/认证/演练技术
top_img: /img/cover-vxlan-new.jpeg
cover: /img/cover-vxlan-new-cover.jpeg
abbrlink: 43ba2901
date: 2024-11-24 01:45:45
swiper_index:
---
# VXLAN ON IP NETWORK技术
VXLAN（Virtual eXtensible Local Area Network，虚拟扩展局域网）是一种网络虚拟化技术，旨在解决传统VLAN在大规模数据中心中的扩展性问题。
VXLAN通过在L3网络上建立L2隧道，将以太网帧封装在UDP报文中进行传输。这种封装方式被称为MAC-in-UDP。
VXLAN隧道的起点和终点设备，负责封装和解封VXLAN报文。
类似于VLAN ID的网络标识符，由24比特组成，理论上可支持多达16M的VXLAN段。
![alt text](VxLAN网络虚拟化隧道技术/vxlan-top.jpeg)

# 参考文献或转载相关：
