---
title: Kubernetes容器编排及虚拟化技术
date: 2024-11-15T06:23:40+00:00
tags:
 - Kebernetes
 - K8s
 - 容器
 - 编排
 - 镜像
 - 虚拟化
 - container
 - vSphere
 - vCenter
 - ESXi
 - NSX
description: " "
categories:
 - AI-X运维
 - 容器/虚拟化/云技术
swiper_index: 10
top_img: /img/background.jpg
cover: /img/cover-virtual-history.png
---

# 容器及虚拟化技术发展
  
  - 物理机：硬件环境，物理资源
  - 虚拟机：硬件环境，物理资源，虚拟资源，虚拟机（共享物理资源）
  - 集装箱：硬件环境，物理资源，虚拟资源，虚拟机，虚拟环境（共享宿主机内核）

![alt text](Kubernetes容器编排及虚拟化技术/virtual-history.png)
  
  **注：集装箱即容器**

# 容器及虚拟化技术术语

  - 编排：通过编排，⽤户可以构建多个容器的应⽤服务，跨集群调度、扩展这些容器，并长期持续管理这些容器和检测健康状况 。
  - 宿主机：
    - 虚拟化的宿主机则是指所在的物理机
    - 容器的宿主机则是指所在的操作系统
      - Linux操作系统可运行Linux容器
      - Windows操作系统则即可运行Windows容器，也可运行Linux容器
  - 容器镜像：一组打包的容器文件

# K8S部署架构，系统架构
![alt text](Kubernetes容器编排及虚拟化技术/k8s-deployment-environment-comparison.png)
![alt text](Kubernetes容器编排及虚拟化技术/kubernetes-architecture.png)
# K8S服务架构，业务架构
![alt text](Kubernetes容器编排及虚拟化技术/k8s-service-expose.jpg)
![alt text](Kubernetes容器编排及虚拟化技术/Ingress_Nodeport_LoadBalancer_top.png)
![alt text](Kubernetes容器编排及虚拟化技术/Ingress_NodePort_LoadBalancer_traffic.jpg)
```
此云提供商控制器监视 Kubernetes 主服务器以添加和删除服务资源，并在云提供商网络中配置第 4 层负载均衡器以代理多个  
Kubernetes 节点上的 NodePort。上图业务架构中显示外部流量如何借助负载均衡器进入 Kubernetes 集群。
```

# K8S服务控制器-service
## K8S服务控制器type:ClusterIP
![alt text](Kubernetes容器编排及虚拟化技术/kind-serivce-ClusterIP-type.jpg)
```
apiVersion: v1
kind: Service
metadata:
  name: employee-producer-service
spec:
  selector:
    app: boot-jar
  ports:
    - protocol: TCP
      port: 80
      targetPort: 8080
  type: ClusterIP
```
## K8S服务控制器type:NodePort
![alt text](Kubernetes容器编排及虚拟化技术/kind-serivce-NodePort-type.jpg)
```
apiVersion: v1
kind: Service
metadata:
  name: employee-producer-service
spec:
  selector:
    app: boot-jar
  ports:
    - protocol: TCP
      port: 80
      targetPort: 8080
      nodePort: 30080
  type: NodePort
```
## K8S服务控制器type:LoadBalancer
![alt text](Kubernetes容器编排及虚拟化技术/kind-serivce-loadbalancer-type.jpg)
```
apiVersion: v1
kind: Service
metadata:
  name: employee-producer-service
spec:
  selector:
    app: boot-jar
  ports:
    - protocol: TCP
      port: 80
      targetPort: 8080
  type: LoadBalancer
```
# K8S Ingress控制器


<p align=center><持续完善中></p>

