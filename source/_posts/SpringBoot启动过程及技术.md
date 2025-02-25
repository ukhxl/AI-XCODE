---
title: SpringBoot技术及启动过程
tags:
  - JAVA
  - SpringBoot
  - SpringApplication
  - ApplicationContext
description: ' '
categories:
  - AI-X开发
  - 编程/开发技术
top_img: /img/cover-springboot.png
cover: /img/cover-springboot.png
abbrlink: 74ab044b
date: 2024-12-12 20:59:16
swiper_index:
sticky:
---
# 什么是Spring Boot?

  Spring Boot是由Pivotal团队提供的全新框架，其设计目的是用来简化新 Spring 应用的初始搭建以及开发过程，该框架使用了特定的方式来进行配置，从而使开发人员不再需要定义样板化的配置。 Spring Boot默认配置了很多框架的使用方式，就像 **Maven整合了所有的Jar包**，**Spring Boot整合了所有的框架**。它的**核心设计思想是∶约定优于配置**，Spring Boot所有开发细节都是依据此思想进行实现的。

# 什么是约定优于配置?

  **约定优于配置（Convention Over Configuration）**，也称作按约定编程，是一种软件设计范式，旨在减少软件开发人员需做决定的数量、获得简单的好处，而又不失灵活性。
  本质是说，开发人员仅需规定应用中不符约定的部分。例如，如果模型中有个名为 User 的类，那么数据库中对应的表就会默认命名为 user。只有在偏离这一约定时，例如将该表命名为"user info"，才需写有关这个名字的配置。我们可以按照这个思路来设想，我们约定 Controller 层就是 Web 请求层可以省略 MVC的配置;我们约定在 Service 结尾的类自动注入事务，就可以省略了 Spring 的切面事务配置。在 Spring 体系中，Spring Boot JPA就是约定优于配置最佳实现之一，不需要关注表结构，我们约定类名即是表名，属性名即是表的字段，String 对应varchar，long 对应 bigint，只有需要一些特殊要求的属性，我们再单独进行配置，按照这个约定我们可以将以前的工作大大简化。
  Spring Boot 体系将约定优于配置的思想展现得淋漓尽致，小到配置文件、中间件的默认配置，大到内置容器、生态中的各种 Starters无不遵循此设计规则。Spring Boot 鼓励各软件组织方创建自己的Starter，创建 Starter 的核心组件之一就是 autoconfigure模块，也是 Starter 的核心功能，在启动的时候进行自动装配，属性默认化配置。可以说正是因为 Spring Boot 简化的配置和众多的 Starters 才让 Spring Boot 变得简单、易用、快速上手，也可以说正是约定优于配置的思想彻底落地才让 Spring Boot 走向辉煌。Spring Boot 约定优于配置的思想让 Spring Boot 项目非常容易上手，让编程变得更简单，其实编程本该很简单，简单才是编程的美。

# Starters

  Spring Boot Starters 基于约定优于配置的理念来设计，**Spring Boot Starter 中有两个核心组件**∶ **自动配置代码**和**提供自动配置模块及其它有用的依赖**。也就意味着当我们项目中引入某个 Starter，即拥有了此软件的默认使用能力，除非我们需要特定的配置，一般情况下我仅需要少量的配置或者不配置即可使用组件对应的功能。Spring Boot 由众多Starter 组成，随着版本的推移 Starter 家族成员也与日俱增。在传统 Maven 项目中通常将一些层、组件拆分为模块来管理，以便相互依赖复用，在 Spring Boot 项目中我们则可以创建自定义 Spring Boot Starter 来达成该目的。
  Spring Boot 拥有强大融合社区开源软件的能力，在没有使用 Spring Boot 之前，我们需要按照每个开源软件的特性，将对应的组件包集成到我们的开发项目中，因为每个组件的设计理念和开发团队都不一致，因此会有很多不同的调用风格在我们的项目中。Spring Boot 整合了主流的开源软件形成了一系列的 Starter，让我们有了一致的编程体验来集成各种软件，Spring Boot 在集成的时候做了大量的优化，让我们在集成的时候往往只需要很少的配置和代码就可以完成。可以说各种 Starters 就是 Spring Boot 最大的优势之一。Spring Boot 是一套全新的框架，它来自于 Spring大家族，因此 Spring 所有具备的功能它都有并且更容易使用;同时还简化了基于 Sp ring 的应用开发，通过少量的代码就能创建一个独立的、产品级别的 Spring 应用。

# Spring Boot 有哪些特性?

 - 使用 Spring 项目引导页面可以在几秒构建一个项目;
 - 方便对外输出各种形式的服务，如 REST API、WebSocket、Web、Streaming、Tasks;
 - 非常简洁的安全策略集成;
 - 支持关系数据库和非关系数据库;
 - 支持运行期内嵌容器，如 Tomcat、Jetty;
 - 强大的开发包，支持热启动;
 - 自动管理依赖;
 - 自带应用监控;
 - 支持各种 IDE，如 IntelliJ IDEA、NetBeans。

# 为什么学习 Spring Boot ?

  Spring Boot本身并不提供Spring框架的核心特性以及扩展功能，只是用于快速、敏捷地开发新一代基于Spring 框架的应用程序。同时它集成了大量常用的第三方库配置（如 Redis、MongoDB、JP A、RabbitMQ、Quartz等），Spring Boot 应用中这些第三方库几乎可以零配置进行开箱即用，大部分的Spring Boot应用都只需要非常少量的配置代码，开发者能够更加专注于业务逻辑。
使用 Spring Boot 开发项目，有以下几方面优势∶

 - Spring Boot 使开发变得简单，提供了丰富的解决方案，快速集成各种解决方案提升开发效率。
 - Spring Boot 使配置变得简单，提供了丰富的 Starters，集成主流开源产品往往只需要简单的配置即可。
 - Spring Boot 使部署变得简单，其本身内嵌启动容器，仅仅需要一个命令即可启动项目，结合Jenkins、Docker 自动化运维非常容易实现。
 - Spring Boot 使监控变得简单，自带监控组件，使用 Actuator轻松监控服务各项状态。

  从软件发展的角度来讲，越简单的开发模式越流行，简单的开发模式解放出更多生产力，让开发人员可以避免将精力耗费在各种配置、语法所设置的门槛上，从而更专注于业务。这点上，Spring Boot已尽可能地简化了应用开发的门槛。Spring Boot 所集成的技术栈，涵盖了各大互联网公司的主流技术，跟着 Spring Boot 的路线去学习，基本可以了解国内外互联网公司的技术特点。

# Spring、Spring Boot 和 Spring Cloud有什么关系?

  Spring最初核心的**两大核心功能** `Spring loC`和 `Spring Aop` 成就了Spring，Spring在这两大核心功能上不断地发展，才有了`Spring事务`、`Spring MVC`等一系列伟大的产品，最终成就了Spring帝国，到了后期 Spring 几乎可以解决企业开发中的所有问题。
  Spring Boot是在强大的 Spring 帝国生态基础上面发展而来，发明Spring Boot不是为了取代 Spring，是为了让人们更容易的使用 Spring。所以说没有 Spring强大的功能和生态，就不会有后期 Spring Boot 的火热，Spring Boot使用约定优于配置的理念，重新重构了Spring 的使用，让 Spring 后续的发展更有生命力。Spring Boot并没有重复制造轮子，它只是将目前各家公司开发的比较成熟、经得起实际考验的服务框架组合起来，通过 Spring Boot风格进行再封装并屏蔽掉复杂的配置和实现原理，最终给开发者提供了一套简单易懂、易部署、易维护的分布式系统开发工具包。
  `Spring Cloud`是一系列框架的有序集合，它利用 Spring Boot的开发便利性巧妙地简化了分布式系统基础设施的开发。服务发现注册、配置中心、消息总线、负载均衡、断路器、数据监控等，都可以用 Spring Boot 的开发风格做到一键启动和部署。`Spring Cloud`是为了解决微服务架构中服务治理而提供的具备一系列功能的开发框架，并且 Spring Cloud是完全基于Spring Boot 而开发，Spring Cloud利用 Spring Boot特性整合了开源行业中优秀的组件，整体对外提供了一套在微服务架构中服务治理的解决方案。
  综上我们可以这样来理解，正是由于 Spring loC和 Spring Aop 两个强大的功能才有了Spring，Spring生态不断的发展才有了Spring Boot，使用 Spring Boot让Spring 更易用更有生命力，Spring Cloud是基于 Spring Boot 开发的一套微服务架构下的服务治理方案。

# Spring Boot 启动过程

1、初始化SpringApplication：负责启动Spring Boot应用程序
2、运行SpringApplication.run()：加载应用配置创建ApplicationContext
3、加载配置：从application.yml文件加载配置信息
4、自动配置：自动配置类库、bean定义自动配置Spring应用：如检测到spring-boot-starter-web依赖，spring boot会自动配置Tomcat和Spring Mvc
5、注册并初始化所有Bean：根据配置和自动配置idea结果，Springboot会注册所有的bean到Spring应用上下文中，并调用他们的初始化方法
6、刷新Spring应用上下文：调用Application.refresh（ 刷新容器，完成bean的创建、依赖注入和初始化)
7、运行所有的ApplicationRunner和CommandLineRunner：如果应用是一个web应用，SpringBoot会启动一个内嵌的web容器（如Tomcat、Jetty、Undertow），并发布应用到web容器中
8、启动嵌入式服务器：如果应用是一个web应用，SpringBoot会启动一个内嵌的web容器（如Tomcat、Jetty、Undertow），并发布应用到web容器中
9、打印启动信息：最后 Spring Boot会打印应用程序的启动信息，包括应用程序的URL、环境等
10、应用程序就绪：到此，Spring Boot应用程序已经完全启动并准备好接收请求

![alt text](SpringBoot启动过程及技术/springboot启动过程_1112_2017.webp)

# Spring Boot 启动原理

## Spring Boot 启动入口与核心注解
Spring Boot 应用的启动入口是一个包含main方法的类，并且这个类上通常会标注@SpringBootApplication注解。这个注解堪称 Spring Boot 启动的关键，它实际上是一个组合注解，由@SpringBootConfiguration、@EnableAutoConfiguration和@ComponentScan这三个注解组成。

### @SpringBootConfiguration

@SpringBootConfiguration本质上是@Configuration注解的扩展，它表明标注的类是一个 Spring Boot 配置类。在 Spring 的体系中，配置类用于向 Spring 容器中注册各种 Bean 定义，这些 Bean 定义会在应用启动时被实例化并管理起来。通过@SpringBootConfiguration，Spring Boot 能够识别出应用的核心配置类，从而以此为基础构建整个应用的配置体系。

### @ComponentScan

@ComponentScan注解的作用是自动扫描指定包及其子包下的所有组件，并将它们注册到 Spring 容器中。在 Spring Boot 应用中，默认会扫描启动类所在包及其子包。这意味着，只要我们将自定义的组件（如@Component、@Service、@Repository等标注的类）放在正确的包路径下，Spring Boot 就能自动发现并管理它们，无需手动配置。这种自动扫描机制极大地简化了开发过程，让我们能够专注于业务逻辑的实现。

### @EnableAutoConfiguration

@EnableAutoConfiguration是 Spring Boot 自动配置的核心注解，它的作用堪称神奇。该注解会根据项目的依赖和配置，自动为 Spring 应用添加必要的配置。例如，当我们在项目中引入了 MySQL 的依赖，@EnableAutoConfiguration会自动配置数据源、连接池、事务管理器等与 MySQL 相关的组件，无需我们手动编写大量的配置文件。这一特性极大地减少了开发过程中的重复劳动，让我们能够快速搭建起一个功能完备的应用。

## SpringApplication 的初始化与启动流程
当我们在main方法中调用SpringApplication.run(YourApplication.class, args)时，实际上是创建并启动了一个SpringApplication实例。这个实例负责整个 Spring Boot 应用的初始化和启动工作，其内部流程如下：
![alt text](SpringBoot启动过程及技术/springbootconfig.jpeg)

### 初始化阶段

创建 SpringApplication 实例：在SpringApplication.run方法被调用时，首先会创建一个SpringApplication实例。在创建过程中，它会根据应用的类型（如 Web 应用、非 Web 应用等）来初始化一些必要的属性和配置。
加载应用配置：SpringApplication 会读取application.properties或application.yml等配置文件，将其中的配置信息加载到应用中。这些配置信息可以覆盖默认的配置，从而实现应用的个性化定制。
扫描自动配置类：SpringApplication 会从META-INF/spring.factories文件中读取所有的自动配置类。这个文件中定义了一系列的自动配置类，它们会根据项目的依赖和配置条件来决定是否生效。
### 启动阶段

创建 Spring 应用上下文：SpringApplication 会创建一个ApplicationContext（应用上下文）实例，它是 Spring 框架的核心，负责管理所有的 Bean 实例和应用的生命周期。
加载 Bean 定义：在应用上下文中，Spring 会根据之前扫描到的组件和配置类，加载并解析所有的 Bean 定义。这些 Bean 定义描述了如何创建和管理 Bean 实例，包括 Bean 的类名、属性、依赖关系等信息。
实例化和初始化 Bean：根据 Bean 定义，Spring 会实例化所有的 Bean，并调用它们的初始化方法（如果有定义的话）。在这个过程中，Spring 会处理 Bean 之间的依赖关系，确保每个 Bean 在使用时都已经被正确初始化。
启动应用：当所有的 Bean 都被成功初始化后，Spring Boot 应用就正式启动了。此时，应用已经准备好接收外部请求，并根据业务逻辑进行处理。

## 条件化配置与自动配置原理
Spring Boot 的自动配置功能之所以如此强大，离不开条件化配置的支持。条件化配置允许我们根据不同的条件来决定是否加载某个配置类或 Bean 定义。在 Spring Boot 中，通过@Conditional注解及其一系列派生注解（如@ConditionalOnClass、@ConditionalOnProperty等）来实现条件化配置。

### @Conditional注解

@Conditional注解是条件化配置的基础，它可以标注在配置类或 Bean 定义方法上。该注解接受一个Condition接口的实现类作为参数，Spring 在加载配置类或实例化 Bean 时，会检查对应的Condition是否满足条件。如果满足条件，则加载该配置类或实例化该 Bean；否则，忽略该配置类或 Bean。

### 自动配置原理

Spring Boot 的自动配置类通常会使用@Conditional及其派生注解来实现条件化加载。例如，@ConditionalOnClass注解会根据类路径中是否存在某个类来决定是否加载配置类。当我们在项目中引入了某个依赖时，对应的自动配置类会因为@ConditionalOnClass的条件满足而被加载，从而实现自动配置。

通过这种条件化配置的方式，Spring Boot 能够根据项目的实际情况，智能地加载必要的配置，避免了不必要的配置和资源浪费，让应用的启动更加高效和灵活。

## 总结
深入理解 Spring Boot 的启动原理，对于我们开发高效、稳定的 Java 应用至关重要。从启动入口的核心注解，到 SpringApplication 的初始化与启动流程，再到条件化配置与自动配置原理，每一个环节都蕴含着 Spring Boot 的设计理念和技术精髓。掌握这些知识，不仅能让我们在开发过程中更加得心应手，还能帮助我们更好地优化应用性能，解决各种潜在的问题。

随着 Spring Boot 的不断发展和演进，其启动原理和功能也将不断完善和优化。作为开发者，我们需要持续关注 Spring Boot 的最新动态，不断学习和探索，以便更好地利用这一强大的框架，为用户提供更加优质的服务和应用。希望本文能为你揭开 Spring Boot 启动原理的神秘面纱，让你在 Java 开发的道路上更进一步。
# 参考文献或转载相关

作者：程序员波特
链接：<https://juejin.cn/post/7327920541989388288>
