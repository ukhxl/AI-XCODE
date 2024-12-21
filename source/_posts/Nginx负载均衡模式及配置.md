---
title: Nginx特性及负载均衡模式及配置
tags:
  - Nginx
  - 负载均衡
description: ' '
categories:
  - AI-X运维
  - 网络技术/软件定义
top_img: /img/defaultcover-top.jpeg
cover: /img/defaultcover-top.jpeg
abbrlink: a1bb3bec
date: 2024-12-04 21:25:30
swiper_index:
sticky:
---
# 🎯Nginx：为什么它如此受欢迎？

    🔜高效、稳定、安全、灵活、模块化。
    ✅主从进程模型：分工合作，高效处理请求。
    ✅高性能Web服务器：应对海量用户访问。
    ✅反向代理与负载均衡：分配流量，提升服务稳定性
    ✅SSL/TLS 终止：保障数据传输安全。
    ✅内容缓存：加速页面渲染，提升用户体验。
![alt text](Nginx负载均衡模式及配置/nginx_popular_1290_1512.webp)
# 正向代理与反向代理
正向代理指代理的是客户端，隐藏真实的客户端地址，服务端不知道实际发起请求的客户端。而反向代理指代理的是服务端，隐藏真实的目标服务器地址，客户端不知道实际提供服务的服务端。

正向代理常见应用场景包括绕过网络限制、保护客户端隐私、提供缓存和优化、实施访问控制等。常用软件：Nginx，Squid，Apache，nat123

反向代理常见应用场景包括负载均衡、高可用性、缓存和加速、安全过滤和防护等。软件：Nginx，Apache，HAProxy，Varnish
![alt text](Nginx负载均衡模式及配置/nginx_proxy_1290_1512.webp)
# Nginx负载均衡介绍

在介绍Nginx的负载均衡实现之前，先简单的说下负载均衡的分类，主要分为**硬件负载均衡**和**软件负载均衡**，硬件负载均衡是使用专门的软件和硬件相结合的设备，设备商会提供完整成熟的解决方案，比如F5，在数据的稳定性以及安全性来说非常可靠，但是相比软件而言造价会更加昂贵；**软件的负载均衡以Nginx这类软件为主，实现的一种消息队列分发机制**。

简单来说所谓的负载均衡就是把很多请求进行分流，将他们分配到不同的服务器去处理。比如我有3个服务器，分别为A、B、C，然后使用Nginx进行负载均衡，使用轮询策略，此时如果收到了9个请求，那么会均匀的将这9个请求分发给A、B、Cf服务器，每一个服务器处理3个请求，这样的话我们可以利用多台机器集群的特性减少单个服务器的压力。
# Nginx实现负载均衡（反向代理）的示例图:
![alt text](Nginx负载均衡模式及配置/反向代理-负载均衡.png)

# 负载均衡策略
NGINX开源支持四种负载平衡方法，而NGINX Plus又增加了两种方法。
    1.Round Robin
    2.Least Connections
    3.IP Hash 
    4.Generic Hash
    5.Least Time (NGINX Plus only)
    6.Random

## 1.Round Robin:
对所有的请求进行轮询发送请求，默认的分配方式。
nginx.conf 配置示例:
```
upstream NLB {
   server www.panchengming.com;
   server www.panchengming2.com;
}
```
注:上面的域名也可以用IP替代。

## 2.Least Connections：
以最少的活动连接数将请求发送到服务器，同样要考虑服务器权重。

nginx.conf 配置示例:
```
upstream NLB {
    least_conn;
    server www.panchengming.com;
    server www.panchengming2.com;
}
```
## 3.IP Hash :
发送请求的服务器由客户机IP地址决定。在这种情况下，使用IPv4地址的前三个字节或整个IPv6地址来计算散列值。该方法保证来自相同地址的请求到达相同的服务器，除非该服务器不可用。
```
upstream NLB {
     ip_hash;
     server www.panchengming.com;
     server www.panchengming2.com;
}
```
## 4.Generic Hash:
请求发送到的服务器由用户定义的键决定，该键可以是文本字符串、变量或组合。
```
upstream NLB {
	    hash $request_uri consistent;
	    server www.panchengming.com;
        server www.panchengming2.com;
	}
```
## 5.Least Time (NGINX Plus only)
对于每个请求，NGINX Plus选择具有最低平均延迟和最低活动连接数的服务器，其中最低平均延迟是根据包含least_time指令的下列参数计算的:
 - header ：从服务器接收第一个字节的时间。
 - last_byte：从服务器接收完整响应的时间。
 - last_byte inflight：从服务器接收完整响应的时间。
```
upstream NLB {
least_time header;
server www.panchengming.com;
server www.panchengming2.com;
}
```
## 6.Random：
每个请求将被传递到随机选择的服务器。如果指定了两个参数，首先，NGINX根据服务器权重随机选择两个服务器，然后使用指定的方法选择其中一个。
 - least_conn ：活动连接的最少数量
 - least_time=header (NGINX Plus)：从服务器接收响应标头的最短平均时间 ($upstream_header_time)。
 - least_time=last_byte (NGINX Plus) ：从服务器接收完整响应的最短平均时间（$upstream_response_time）。
```
upstream NLB {
random two least_time=last_byte;
server www.panchengming.com;
server www.panchengming2.com;
}
```

# 参考文献或转载相关：
