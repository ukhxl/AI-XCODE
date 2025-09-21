---
title: Citrix Virtual Apps and Desktops 虚拟化解决方案
date: 2025-09-21T19:05:38+01:00
tags:
 - Citrix Virtual Apps and Desktops
 - Citrix Virtual Apps
 - Citrix Virtual DesktopsStudio
 - Delivery Controller
 - Virtual Delivery Agent (VDA)
 - Citrix StoreFront
 - Citrix Studio
 - Citrix Gateway
 - Citrix Workspace
description: " "
categories:
 - AI-X运维
 - 容器/虚拟化/云技术
swiper_index: 
sticky: 
top_img: /img/defaultcover-top.jpeg
cover: /img/defaultcover-top.jpeg
---

Citrix Virtual Apps and Desktops 是虚拟化解决方案。利用这些方案，IT 可以在提供随时随地访问任何设备的同时，控制虚拟机、应用程序、许可和安全性。

Citrix Virtual Apps and Desktops 允许执行以下操作：

 - 最终用户独立于设备的操作系统和界面运行应用程序和桌面。
 - 管理员管理网络并控制来自选定设备或所有设备的访问。
 - 管理员从单个数据中心管理整个网络。

Citrix Virtual Apps and Desktops 共享统一的体系结构 FlexCast Management Architecture (FMA)。FMA 的主要功能是可以通过单个站点和集成预配运行多个版本的 Citrix Virtual Apps 或 Citrix Virtual Desktops。


# **关键组件**
如果您是 Citrix Virtual Apps and Desktops 的新用户，本文将非常有用。

此图显示了典型部署（称为“站点”）中的主要组件。
![alt text](<Citrix Virtual Apps and Desktops 虚拟化解决方案/components-new-op.png>)


## **Delivery Controller**
Delivery Controller 是站点的中心管理组件。每个站点有一个或多个 Delivery Controller。至少安装在数据中心内的一个服务器上。为实现站点可靠性和可用性，将 Controller 安装在多个服务器上。如果您的部署中包括虚拟机管理程序或其他服务，Controller 服务将与其进行通信，以：

    分发应用程序和桌面
    对用户进行身份验证和管理用户访问
    代理用户与其桌面和应用程序之间的连接
    优化用户连接
    平衡这些连接的负载

Controller 的 Broker Service 跟踪登录的用户和登录位置、用户拥有的会话资源以及用户是否需要重新连接到现有应用程序。Broker Service 运行 PowerShell cmdlet 并通过 TCP 端口 80 与 VDA 上的 Broker Agent 通信。它不可以使用 TCP 端口 443。

Monitor Service 收集历史数据并将其放置在监视数据库中。此服务使用 TCP 端口 80 或 443。

来自 Controller 服务的数据存储在站点数据库中。

Controller 管理桌面的状态，根据需要和管理配置启动和停止桌面。

## **数据库**
每个站点至少需要一个 Microsoft SQL Server 数据库，用于存储配置和会话信息。此数据库存储组成 Controller 的服务所收集并管理的数据。在数据中心内安装此数据库，并确保此数据库与 Controller 建立持续型连接。

站点还使用一个配置日志记录数据库和一个监视数据库。默认情况下，这些数据库与站点数据库安装在相同的位置，但您可以对此进行更改。

## **Virtual Delivery Agent (VDA)**
VDA 安装在站点中要供用户使用的各个物理计算机或虚拟机上。这些计算机提供应用程序或桌面。VDA 使计算机能够向 Controller 注册，Controller 进而允许向用户提供它所托管的计算机和资源。VDA 建立并管理计算机与用户设备之间的连接。VDA 还验证 Citrix 许可证是否对用户或会话可用，并应用为会话配置的策略。

VDA 通过 VDA 中的 Broker Agent 将会话信息传递给 Controller 中的 Broker Service。托管多个插件并收集实时数据的 Broker 代理。它通过 TCP 端口 80 与 Controller 通信。

“VDA”一词通常用于指代理和安装了该代理的计算机。

VDA 可用于单会话和多会话 Windows 操作系统。适用于多会话 Windows 操作系统的 VDA 允许多个用户同时连接到服务器。适用于单会话 Windows 操作系统的 VDA 每次仅允许一个用户连接到桌面。还可以使用 Linux VDA。

## **Citrix StoreFront**
StoreFront 负责对用户进行身份验证，并管理用户访问的桌面和应用程序的存储。它可以托管企业应用商店，使用户可以自助访问您为其提供的桌面和应用程序。StoreFront 还跟踪用户的应用程序订阅、快捷方式名称以及其他数据。这有助于确保用户在多个设备之间具有一致的体验。

## **Citrix Workspace 应用程序**
Citrix Workspace 应用程序安装在用户设备和其他端点（例如虚拟桌面）上，使用户能够快速、安全地自助访问文档、应用程序和桌面。通过 Citrix Workspace 应用程序，可以按需访问 Windows、Web 和软件即服务 (SaaS) 应用程序。对于无法安装设备特定的 Citrix Workspace 应用程序软件的设备，适用于 HTML5 的 Citrix Workspace 应用程序通过与 HTML5 兼容的 Web 浏览器提供了一个连接。

## **Studio**
可以使用下面两个管理控制台管理您的 Citrix Virtual Apps and Desktops 部署：Web Studio（基于 Web）和 Citrix Studio（基于 Windows）。本产品文档仅涉及 Web Studio。有关 Citrix Studio 的信息，请参阅 Citrix Virtual Apps and Desktops 7 2212 或更早版本。

## **网络 Studio**
Web Studio 是一个基于 Web 的管理控制台，允许您配置和管理本地 Citrix Virtual Apps and Desktops 部署。它专为改善用户体验而设计，通常比 Citrix Studio（基于 Windows 的管理控制台）响应速度更快。请参阅安装 Web Studio。

## **Citrix Studio**
Citrix Studio 是在其中配置和管理 Citrix Virtual Apps and Desktops 部署的管理控制台。Citrix Studio 无需在单独的管理控制台中管理应用程序和桌面的交付。Citrix Studio 提供的向导将指导您完成设置环境、创建托管应用程序和桌面的工作负载以及将应用程序和桌面分配给用户的操作。还可以使用 Studio 为站点分配和跟踪 Citrix 许可证。

Citrix Studio 从 Controller 中的 Broker Service 获取所显示的信息，它通过 TCP 端口 80 通信。

## **Secure Private Access**
Citrix Secure Private Access 本地解决方案能够使用 StoreFront 作为 Web 和 SaaS 应用程序的统一访问门户，使用虚拟应用程序和桌面作为 Citrix Workspace 的集成部分，轻松为基于浏览器的应用程序（内部 Web 应用程序和 SaaS 应用程序）提供零信任网络访问权限，从而增强组织的整体安全性与合规性状况。该解决方案与 NetScaler 和 StoreFront 的现有版本兼容，无需对各版本进行任何更改。有关详细信息，请参阅本地 Secure Private Access。

## **Citrix Director**
Director 是一款基于 Web 的工具，IT 支持团队和技术支持团队可以利用该工具监控环境和对问题进行故障排除，以避免这些问题危及系统，并可以为最终用户执行支持任务。可以使用一个 Director 部署连接到和监视多个 Citrix Virtual Apps 或 Citrix Virtual Desktops 站点。

Director 显示：

    来自 Controller 中的 Broker Service 的实时会话数据，其中包括 Broker Service 从 VDA 中的 Broker Agent 获取的数据。

    来自 Controller 中的 Monitor Service 的历史站点数据。

Director 使用 Citrix Gateway 设备捕获的 ICA 性能和启发数据来基于数据生成分析信息，然后将其呈现给管理员。

还可以使用 Windows 远程协助通过 Director 查看用户会话并与之交互。

## **Citrix 许可证服务器**
许可证服务器管理您的 Citrix 产品许可证。它与 Controller 通信以管理每个用户会话的许可，与 Studio 通信以分配许可证文件。站点必须至少具有一个许可证服务器以存储和管理您的许可证文件。

## **虚拟机管理程序或其他服务**
虚拟机管理程序或其他服务托管站点中的虚拟机。这些虚拟机可以是用于托管应用程序和桌面的 VM，也可以是用于托管 Citrix Virtual Apps and Desktops 组件的 VM。虚拟机管理程序安装在完全专用于运行虚拟机管理程序和托管虚拟机的主机计算机上。

Citrix Virtual Apps and Desktops 支持各种虚拟机管理程序和其他服务。

虽然许多部署都需要虚拟机管理程序，但您不需要虚拟机管理程序即可提供 Remote PC Access。使用 Provisioning Services (PVS) 预配 VM 时，也不需要虚拟机管理程序。

# **其他组件**
以下组件也可以包含在 Citrix Virtual Apps and Desktops 部署中。有关详细信息，请参阅其文档。

## **Citrix Provisioning**
Citrix Provisioning（以前称为 Provisioning Services）是在某些版本中提供的一个可选组件。它是 MCS 的备选方式，用于预配虚拟机。MCS 创建主映像的副本，PVS 通过流技术将主映像推送到用户设备。PVS 执行此操作时无需使用虚拟机管理程序，因此，您可以使用它来托管物理机。PVS 与 Controller 通信以向用户提供资源。

## **Citrix Gateway**
用户从公司防火墙外部连接时，Citrix Virtual Apps and Desktops 可以使用 Citrix Gateway（以前称为 Access Gateway 和 NetScaler Gateway）技术保护这些与 TLS 的连接的安全性。Citrix Gateway 或 VPX 虚拟设备是在隔离区域 (DMZ) 中部署的 SSL VPN 设备。它通过公司防火墙提供单个安全访问点。

## *Citrix SD-WAN**
在向位于远程位置（例如分支机构）的用户交付虚拟桌面的部署中，可以通过 Citrix SD-WAN 技术来优化性能。Repeater 可以跨 WAN 加快性能。通过在网络中使用 Repeater，分支机构的用户将在 WAN 上体验到像 LAN 一般的性能。例如，Citrix SD-WAN 可以设置用户体验不同部分的优先级，以便实现特定目的，例如，通过网络发送大型文件或打印作业时，位于分支机构的用户体验不会降低。HDX WAN 优化提供令牌索引化压缩和重复数据删除功能，极大地降低了带宽要求并改进了性能。

# **典型部署的工作原理**
站点由具有专用角色的计算机组成，用于实现可扩展性、高可用性和故障转移，并提供采用安全设计的解决方案。站点包括安装 VDA 的服务器和桌面计算机，以及用于管理访问权限的 Delivery Controller。
![alt text](<Citrix Virtual Apps and Desktops 虚拟化解决方案/deployment-overview.png>)


VDA 使用户能够连接到桌面和应用程序。它安装在数据中心内的虚拟机上以实现大多数交付方法，但是也可以安装在物理 PC 上以用于 Remote PC Access。

Controller 由独立的 Windows 服务组成，用于管理资源、应用程序和桌面，并优化和平衡用户连接。每个站点有一个或多个 Controller。由于会话受延迟、带宽和网络可靠性的影响，因此如有可能，请将所有 Controller 放置在同一个 LAN 中。

用户绝对不能直接访问 Controller。VDA 充当用户和 Controller 之间的媒介。当用户使用 StoreFront 登录时，其凭据将传递到 Controller 上的 Broker Service。然后，Broker Service 将根据为其设置的策略获取配置文件和可用的资源。

# **用户连接的处理方式**
要启动会话，用户将通过用户设备上安装的 Citrix Workspace 应用程序或 StoreFront Web 站点进行连接。

用户选择所需的物理桌面、虚拟桌面或虚拟应用程序。

用户的凭据按照此路径进行传递以访问 Controller，Controller 通过与 Broker Service 通信确定所需的资源。Citrix 建议管理员在 StoreFront 上放置一个 SSL 证书以加密来自 Citrix Workspace 应用程序的凭据。
![alt text](<Citrix Virtual Apps and Desktops 虚拟化解决方案/user-connections.png>)


Broker Service 决定允许用户访问的桌面和应用程序。

验证凭据后，有关可用应用程序或桌面的信息将通过 StoreFront-Citrix Workspace 应用程序路径发送回用户。用户选择此列表中的应用程序或桌面时，该信息按照相反路径返回到 Controller。Controller 随后决定托管特定应用程序或桌面的 VDA。

Controller 将用户的凭据通过消息发送给 VDA，然后将关于用户和连接的所有数据发送给 VDA。VDA 接受连接，并将该信息按相同路径发送回 Citrix Workspace 应用程序。在 StoreFront 上收集一组必需参数。这些参数随后被发送到 Citrix Workspace 应用程序，作为 Citrix-Workspace 应用程序-StoreFront 协议对话的一部分，或者转换为 Independent Computing Architecture (ICA) 文件并下载。只要站点经过正确设置，凭据在整个流程均保留加密状态。

ICA 文件被复制到用户设备上，并在设备与 VDA 上运行的 ICA 堆栈之间建立直接连接。此连接绕过管理基础结构（Citrix Workspace 应用程序、StoreFront 和 Controller）。

Citrix Workspace 应用程序与 VDA 之间的连接使用 Citrix Gateway 协议 (CGP)。如果连接丢失，通过会话可靠性功能，用户可以重新连接到 VDA，而无需通过管理基础结构重新启动。可以在 Citrix 策略中启用或禁用会话可靠性。

客户端连接到 VDA 后，VDA 将通知 Controller 用户已登录。然后，Controller 将此信息发送到站点数据库，并开始在监视数据库中记录数据。

# **数据访问的工作方式**
每个 Citrix Virtual Apps and Desktops 会话都将生成 IT 能够通过 Studio 或 Director 访问的数据。通过使用 Studio，管理员可以访问 Broker Agent 中的实时数据，以便管理站点。Director 访问监视数据库中存储的相同数据以及历史数据。它还从 NetScaler Gateway 访问 HDX 数据以便技术支持人员提供支持以及进行故障排除。
![alt text](<Citrix Virtual Apps and Desktops 虚拟化解决方案/data-access.png>)


在 Controller 内部，Broker Service 报告计算机上的每个会话的会话数据，以提供实时数据。Monitor Service 还跟踪实时数据并将其作为历史数据存储在监视数据库中。

Studio 只与 Broker Service 通信。它只访问实时数据。Director 可以与 Broker Service 通信（通过 Broker Agent 中的插件）以访问站点数据库。

Director 还可以访问 Citrix Gateway 以获取与 HDX 数据有关的信息。

# **交付桌面和应用程序**
为计算机目录设置将交付应用程序和桌面的计算机。然后，创建交付组，交付组指定将提供的应用程序和桌面（使用目录中的计算机）以及哪些用户可以访问它们。（可选）之后可以创建应用程序组来管理应用程序的集合。

## **计算机目录**
计算机目录是作为单个实体进行管理的虚拟机或物理机集合。这些计算机及其中的应用程序或虚拟桌面是要提供给用户的资源。目录中的所有计算机安装相同的操作系统和相同的 VDA。这些计算机上还具有相同的应用程序或虚拟桌面。

通常，您创建一个主映像，然后使用此主映像在目录中创建完全相同的 VM。对于 VM，您可以为该目录中的计算机指定预配方法： Citrix 工具（Citrix Provisioning 或 MCS）或其他工具。也可以使用您自己的现有映像。在这种情况下，必须单独或统一使用第三方电子软件分发 (ESD) 工具管理目标设备。

有效的计算机类型包括：

 **多会话操作系统：**具有多会话操作系统的虚拟机或物理计算机。用于交付 Citrix Virtual Apps 发布的应用程序（也称为基于服务器的托管应用程序）和 Citrix Virtual Apps 发布的桌面（也称为服务器托管的桌面）。这些计算机允许多个用户同时与其建立连接。
 **单会话操作系统：** 配备单会话操作系统的虚拟机或物理机。用于交付 VDI 桌面 （运行可以有选择地个性化的单会话操作系统的桌面）、VM 托管应用程序（来自单会话操作系统的应用程序）以及托管的物理桌面。一次仅允许一个用户连接到其中的一台计算机。
 **Remote PC Access：**支持远程用户从任何运行 Citrix Workspace 应用程序的设备访问其物理办公 PC。办公 PC 通过 Citrix Virtual Desktops 部署进行管理，同时要求在允许列表中指定用户设备。
有关详细信息，请参阅 Citrix Virtual Apps and Desktops 映像管理和创建计算机目录。

## **交付组**
交付组指定哪些用户可以访问哪些计算机上的哪些应用程序、桌面或两者。交付组包含计算机目录中的计算机和具有站点访问权限的 Active Directory 用户。可以按照用户所属的 Active Directory 组将其分配到您的交付组，因为 Active Directory 组和交付组是对要求相似的用户进行分组的方式。

每个交付组都可以包含多个目录中的计算机，每个目录可以向多个交付组提供计算机。但是，一台计算机一次只能属于一个交付组。

可以定义交付组中的用户可以访问的资源。例如，要向不同的用户提供不同的应用程序，可以在一个目录的主映像上安装所有应用程序，并在该目录中创建足够多的计算机以在多个交付组之间分发。然后，可以配置每个交付组，以交付计算机上安装的不同应用程序子集。

有关详细信息，请参阅创建交付组。

## **应用程序组**
与使用多个交付组相比，应用程序组提供应用程序管理和资源控制优势。通过使用标记限制功能，可以使用现有计算机来完成多个发布任务，从而节省与部署和管理更多计算机有关的成本。标记限制可以视为对交付组中的计算机进行划分（或分区）。对交付组中的一部分计算机进行隔离和故障排除时，应用程序组也很有用。

# 参考文献或转载相关：
https://docs.citrix.com/zh-cn/citrix-virtual-apps-desktops/technical-overview.html