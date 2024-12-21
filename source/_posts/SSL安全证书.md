---
title: SSL安全证书
tags:
  - SSL证书
  - openssl
  - xca证书工具
categories:
  - AI-X安全
  - SSL证书安全
swiper_index: 10
top_img: /img/background.jpg
cover: /img/ssl-certificate.png
abbrlink: bba57572
date: 2024-11-05 20:10:50
---
# Exchange邮件服务器证书

# 思科ESA邮件网关证书

  注意事项：
  
  - 需要PKCS#12的证书格式，证书的扩展名可以是.pfx
  - 导入证书验证时需要证书链
  - 证书命令：openssl pkcs12 -export -out your_output_cert.pfx -inkey your_private_key.key -in your_public_key.cer **-certfile** Certificate-chain.cer