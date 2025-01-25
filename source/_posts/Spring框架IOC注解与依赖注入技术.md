---
title: Spring框架IoC及AOP技术
tags:
  - IoC
  - DI
  - Spring
description: ' '
categories:
  - AI-X开发
  - 编程/开发技术
top_img: /img/cover-ioc-aop.png
cover: /img/cover-ioc-aop-cover.png
abbrlink: bda79941
date: 2024-12-15 17:53:06
swiper_index:
sticky:
---
>IoC & AOP 不是 Spring 提出来的，它们在 Spring 之前其实已经存在了，只不过当时更加偏向于理论。Spring 在技术层次将这两个思想进行了很好的实现。

# IoC （Inversion of control ）
## 什么是 IoC?
IoC （Inversion of Control ）即控制反转/反转控制。它是一种思想不是一个技术实现。描述的是：Java 开发领域对象的创建以及管理的问题。
例如：现有类 A 依赖于类 B
 - **传统的开发方式 ：**往往是在类 A 中手动通过 new 关键字来 new 一个 B 的对象出来
 - **使用 IoC 思想的开发方式 ：**不通过 new 关键字来创建对象，而是通过 IoC 容器(Spring 框架) 来帮助我们实例化对象。我们需要哪个对象，直接从 IoC 容器里面去取即可。
从以上两种开发方式的对比来看：我们 “丧失了一个权力” (创建、管理对象的权力)，从而也得到了一个好处（不用再考虑对象的创建、管理等一系列的事情）

## 为什么叫控制反转?

**控制 ：**指的是对象创建（实例化、管理）的权力
**反转 ：**控制权交给外部环境（IoC 容器）

![alt text](Spring框架IOC注解与依赖注入技术/iocandnoioc.jpeg)
## IoC 解决了什么问题?
IoC 的思想就是两方之间不互相依赖，由第三方容器来管理相关资源。这样有什么好处呢？

    对象之间的耦合度或者说依赖程度降低；
    资源变的容易管理；比如你用 Spring 容器提供的话很容易就可以实现一个单例。

例如：现有一个针对 User 的操作，利用 Service 和 Dao 两层结构进行开发

在没有使用 IoC 思想的情况下，Service 层想要使用 Dao 层的具体实现的话，需要通过 new 关键字在UserServiceImpl 中手动 new 出 IUserDao 的具体实现类 UserDaoImpl（不能直接 new 接口类）。

很完美，这种方式也是可以实现的，但是我们想象一下如下场景：

开发过程中突然接到一个新的需求，针对IUserDao 接口开发出另一个具体实现类。因为 Server 层依赖了IUserDao的具体实现，所以我们需要修改UserServiceImpl中 new 的对象。如果只有一个类引用了IUserDao的具体实现，可能觉得还好，修改起来也不是很费力气，但是如果有许许多多的地方都引用了IUserDao的具体实现的话，一旦需要更换IUserDao 的实现方式，那修改起来将会非常的头疼。
![alt text](Spring框架IOC注解与依赖注入技术/iocandnoioc-2.jpeg)

使用 IoC 的思想，我们将对象的控制权（创建、管理）交由 IoC 容器去管理，我们在使用的时候直接向 IoC 容器 “要” 就可以了

![alt text](Spring框架IOC注解与依赖注入技术/iocandnoioc-3.jpeg)
## IoC 和 DI 有区别吗？
IoC（Inverse of Control:控制反转）是一种设计思想或者说是某种模式。这个设计思想就是 将原本在程序中手动创建对象的控制权交给第三方比如 IoC 容器。 对于我们常用的 Spring 框架来说， IoC 容器实际上就是个 Map（key，value）,Map 中存放的是各种对象。不过，IoC 在其他语言中也有应用，并非 Spring 特有。

IoC 最常见以及最合理的实现方式叫做依赖注入（Dependency Injection，简称 DI）。

老马（Martin Fowler）在一篇文章中提到将 IoC 改名为 DI，原文如下，原文地址：
martinfowler.com/articles/in… 。

![alt text](Spring框架IOC注解与依赖注入技术/iocandnoioc-4.jpeg)
老马的大概意思是 IoC 太普遍并且不表意，很多人会因此而迷惑，所以，使用 DI 来精确指名这个模式比较好。

# AOP（Aspect oriented programming）
这里不会涉及太多专业的术语，核心目的是将 AOP 的思想说清楚。

## 什么是 AOP？
AOP（Aspect Oriented Programming）即面向切面编程，AOP 是 OOP（面向对象编程）的一种延续，二者互补，并不对立。

AOP 的目的是将横切关注点（如日志记录、事务管理、权限控制、接口限流、接口幂等等）从核心业务逻辑中分离出来，通过动态代理、字节码操作等技术，实现代码的复用和解耦，提高代码的可维护性和可扩展性。OOP 的目的是将业务逻辑按照对象的属性和行为进行封装，通过类、对象、继承、多态等概念，实现代码的模块化和层次化（也能实现代码的复用），提高代码的可读性和可维护性。

## AOP 为什么叫面向切面编程？
AOP 之所以叫面向切面编程，是因为它的核心思想就是将横切关注点从核心业务逻辑中分离出来，形成一个个的切面（Aspect） 。

![alt text](Spring框架IOC注解与依赖注入技术/AOPAOP-1.jpeg)
这里顺带总结一下 AOP 关键术语（不理解也没关系，可以继续往下看）：
    横切关注点（cross-cutting concerns） ：多个类或对象中的公共行为（如日志记录、事务管理、权限控制、接口限流、接口幂等等）。
    切面（Aspect） ：对横切关注点进行封装的类，一个切面是一个类。切面可以定义多个通知，用来实现具体的功能。
    连接点（JoinPoint） ：连接点是方法调用或者方法执行时的某个特定时刻（如方法调用、异常抛出等）。
    通知（Advice） ：通知就是切面在某个连接点要执行的操作。通知有五种类型，分别是前置通知（Before）、后置通知（After）、返回通知（AfterReturning）、异常通知（AfterThrowing）和环绕通知（Around）。前四种通知都是在目标方法的前后执行，而环绕通知可以控制目标方法的执行过程。
    切点（Pointcut） ：一个切点是一个表达式，它用来匹配哪些连接点需要被切面所增强。切点可以通过注解、正则表达式、逻辑运算等方式来定义。比如 execution(* com.xyz.service..*(..))匹配 com.xyz.service 包及其子包下的类或接口。
    织入（Weaving） ：织入是将切面和目标对象连接起来的过程，也就是将通知应用到切点匹配的连接点上。常见的织入时机有两种，分别是编译期织入（Compile-Time Weaving 如：AspectJ）和运行期织入（Runtime Weaving 如：AspectJ、Spring AOP）。

## AOP 常见的通知类型有哪些？
![alt text](Spring框架IOC注解与依赖注入技术/AOPAOP-2.jpeg)

    Before（前置通知）：目标对象的方法调用之前触发
    After （后置通知）：目标对象的方法调用之后触发
    AfterReturning（返回通知）：目标对象的方法调用完成，在返回结果值之后触发
    AfterThrowing（异常通知）：目标对象的方法运行中抛出 / 触发异常后触发。AfterReturning 和 AfterThrowing 两者互斥。如果方法调用成功无异常，则会有返回值；如果方法抛出了异常，则不会有返回值。
    Around （环绕通知）：编程式控制目标对象的方法调用。环绕通知是所有通知类型中可操作范围最大的一种，因为它可以直接拿到目标对象，以及要执行的方法，所以环绕通知可以任意的在目标对象的方法调用前后搞事，甚至不调用目标对象的方法

## AOP 解决了什么问题？
OOP 不能很好地处理一些分散在多个类或对象中的公共行为（如日志记录、事务管理、权限控制、接口限流、接口幂等等），这些行为通常被称为 横切关注点（cross-cutting concerns） 。如果我们在每个类或对象中都重复实现这些行为，那么会导致代码的冗余、复杂和难以维护。

AOP 可以将横切关注点（如日志记录、事务管理、权限控制、接口限流、接口幂等等）从 核心业务逻辑（core concerns，核心关注点） 中分离出来，实现关注点的分离。

![alt text](Spring框架IOC注解与依赖注入技术/AOPAOP-3.jpeg)
以日志记录为例进行介绍，假如我们需要对某些方法进行统一格式的日志记录，没有使用 AOP 技术之前，我们需要挨个写日志记录的逻辑代码，全是重复的的逻辑。
```
public CommonResponse<Object> method1() {
      // 业务逻辑
      xxService.method1();
      // 省略具体的业务处理逻辑
      // 日志记录
      ServletRequestAttributes attributes = (ServletRequestAttributes) RequestContextHolder.getRequestAttributes();
      HttpServletRequest request = attributes.getRequest();
      // 省略记录日志的具体逻辑 如：获取各种信息，写入数据库等操作...
      return CommonResponse.success();
}

public CommonResponse<Object> method2() {
      // 业务逻辑
      xxService.method2();
      // 省略具体的业务处理逻辑
      // 日志记录
      ServletRequestAttributes attributes = (ServletRequestAttributes) RequestContextHolder.getRequestAttributes();
      HttpServletRequest request = attributes.getRequest();
      // 省略记录日志的具体逻辑 如：获取各种信息，写入数据库等操作...
      return CommonResponse.success();
}
​
// ...
```
使用 AOP 技术之后，我们可以将日志记录的逻辑封装成一个切面，然后通过切入点和通知来指定在哪些方法需要执行日志记录的操作。
```
// 日志注解
@Target({ElementType.PARAMETER,ElementType.METHOD})
@Retention(RetentionPolicy.RUNTIME)
@Documented
public @interface Log {
​
    /**
     * 描述
     */
    String description() default "";
​
    /**
     * 方法类型 INSERT DELETE UPDATE OTHER
     */
    MethodType methodType() default MethodType.OTHER;
}
​
// 日志切面
@Component
@Aspect
public class LogAspect {
  // 切入点，所有被 Log 注解标注的方法
  @Pointcut("@annotation(cn.javaguide.annotation.Log)")
  public void webLog() {
  }
​
   /**
   * 环绕通知
   */
  @Around("webLog()")
  public Object doAround(ProceedingJoinPoint joinPoint) throws Throwable {
    // 省略具体的处理逻辑
  }
​
  // 省略其他代码
}
```
这样的话，我们一行注解即可实现日志记录：
```
@Log(description = "method1",methodType = MethodType.INSERT)
public CommonResponse<Object> method1() {
      // 业务逻辑
      xxService.method1();
      // 省略具体的业务处理逻辑
      return CommonResponse.success();
}
```
## AOP 的应用场景有哪些？
    日志记录：自定义日志记录注解，利用 AOP，一行代码即可实现日志记录。
    性能统计：利用 AOP 在目标方法的执行前后统计方法的执行时间，方便优化和分析。
    事务管理：@Transactional 注解可以让 Spring 为我们进行事务管理比如回滚异常操作，免去了重复的事务管理逻辑。@Transactional注解就是基于 AOP 实现的。
    权限控制：利用 AOP 在目标方法执行前判断用户是否具备所需要的权限，如果具备，就执行目标方法，否则就不执行。例如，SpringSecurity 利用@PreAuthorize 注解一行代码即可自定义权限校验。
    接口限流：利用 AOP 在目标方法执行前通过具体的限流算法和实现对请求进行限流处理。
    缓存管理：利用 AOP 在目标方法执行前后进行缓存的读取和更新。
    ……

## AOP 实现方式有哪些？
AOP 的常见实现方式有动态代理、字节码操作等方式。

Spring AOP 就是基于动态代理的，如果要代理的对象，实现了某个接口，那么 Spring AOP 会使用 JDK Proxy，去创建代理对象，而对于没有实现接口的对象，就无法使用 JDK Proxy 去进行代理了，这时候 Spring AOP 会使用 Cglib 生成一个被代理对象的子类来作为代理，如下图所示：

![alt text](Spring框架IOC注解与依赖注入技术/AOPAOP-4.jpeg)
当然你也可以使用 AspectJ ！Spring AOP 已经集成了 AspectJ ，AspectJ 应该算的上是 Java 生态系统中最完整的 AOP 框架了。
Spring AOP 属于运行时增强，而 AspectJ 是编译时增强。 Spring AOP 基于代理(Proxying)，而 AspectJ 基于字节码操作(Bytecode Manipulation)。
Spring AOP 已经集成了 AspectJ ，AspectJ 应该算的上是 Java 生态系统中最完整的 AOP 框架了。AspectJ 相比于 Spring AOP 功能更加强大，但是 Spring AOP 相对来说更简单，
如果我们的切面比较少，那么两者性能差异不大。但是，当切面太多的话，最好选择 AspectJ ，它比 Spring AOP 快很多。
# Spring框架之IOC注解

## 针对类的注解

 - @Component 修饰一个类，将 这个类交给Spring 管理
它有三个功能类似的衍生注解

 - @Controller：web 层
 - @Service：业务 层
 - @Repository：DAO 层

## 属性注入的注解

 - @Value：普通属性

 - @Autowired：对象类型属性，按照 “类型 ” 完成属性注入。要想实现 按照 “名称” 完成 属性注入，必须 和 @Qualifier 一起使用。

 - @Resource：对象类型属性，按照 “名称” 完成 属性注入。

## Bean 的生命周期注解

 - @PostConstruct：初始化
 - @PreDestroy：销毁

## Bean 作用范围注解：@Scope

 - singleton：默认单例
 - prototype：多例
 - request：
 - session：
 - globalsession：

# spring framework体系结构及内部各模块jar之间的maven依赖关系

　　很多人都在用spring开发java项目，但是配置maven依赖的时候并不能明确要配置哪些spring的jar，经常是胡乱添加一堆，编译或运行报错就继续配置jar依赖，导致spring依赖混乱，甚至下一次创建相同类型的工程时也不知道要配置哪些spring的依赖，只有拷贝，其实，当初我就是这么干的！

　　spring的jar包只有20个左右，每个都有相应的功能，一个jar还可能依赖了若干其他jar，所以，搞清楚它们之间的关系，配置maven依赖就可以简洁明了，下面举个例子：
要在普通java工程使用spring框架，需要哪些jar呢？只要一个
```
<dependency>
    <groupId>org.springframework</groupId>
    <artifactId>spring-context</artifactId>
    <version>3.2.17.RELEASE</version>
</dependency>
```
那要在web工程中引入spring mvc呢？也只要配置一个依赖
```
<dependency>
    <groupId>org.springframework</groupId>
    <artifactId>spring-webmvc</artifactId>
    <version>3.2.17.RELEASE</version>
</dependency>
```
　　为什么可以这样配置？接下来我们以spring 3.2.17.RELEASE版本为例，介绍spring框架结构，spring 4稍有不同，将在最后介绍
　　spring官网给出了一张spring3的结构图
![alt text](Spring框架IOC注解与依赖注入技术/spring-framework-runtime.png)

　　图中将spring分为5个部分：`core`、`aop`、`data access`、`web`、`test`，图中每个圆角矩形都对应一个jar，如果在maven中配置，所有这些jar的`“groupId”`都是`“org.springframework”`，每个jar有一个不同的“artifactId”，另外，“instrumentation”有两个jar，还有一个“spring-context-support”图中没有列出，所以spring3的jar包一共是19个

　　下面介绍这5个部分的jar以及依赖关系

## Spring core

　　core部分包含4个模块

spring-core：依赖注入IoC与DI的最基本实现
spring-beans：Bean工厂与bean的装配
spring-expression：spring表达式语言
spring-context：spring的context上下文即IoC容器
　　它们的完整依赖关系

![alt text](Spring框架IOC注解与依赖注入技术/spring-framework-core.png)

　　因为spring-core依赖了commons-logging，而其他模块都依赖了spring-core，所以整个spring框架都依赖了commons-logging，如果有自己的日志实现如log4j，可以排除对commons-logging的依赖，没有日志实现而排除了commons-logging依赖，编译报错
```
<dependency>
    <groupId>org.springframework</groupId>
    <artifactId>spring-context</artifactId>
    <version>3.2.17.RELEASE</version>
    <exclusions>
        <exclusion>
            <groupId>commons-logging</groupId>
            <artifactId>commons-logging</artifactId>
        </exclusion>
    </exclusions>
</dependency>
```

## Spring aop
　　aop部分包含4个模块

spring-aop：面向切面编程
spring-aspects：集成AspectJ
spring-instrument：提供一些类级的工具支持和ClassLoader级的实现，用于服务器
spring-instrument-tomcat：针对tomcat的instrument实现
　　它们的依赖关系

![alt text](Spring框架IOC注解与依赖注入技术/spring-framework-AOP.png)

## Spring data access
　　data access部分包含5个模块

spring-jdbc：jdbc的支持
spring-tx：事务控制
spring-orm：对象关系映射，集成orm框架
spring-oxm：对象xml映射
spring-jms：java消息服务
　　它们的依赖关系

![alt text](Spring框架IOC注解与依赖注入技术/spring-framework-DATA-ACCESS.png)

## Spring web
　　web部分包含4个模块

spring-web：基础web功能，如文件上传
spring-webmvc：mvc实现
spring-webmvc-portlet：基于portlet的mvc实现
spring-struts：与struts的集成，不推荐，spring4不再提供
　　它们的依赖关系

![alt text](Spring框架IOC注解与依赖注入技术/spring-framework-web.png)

## Spirng test
　　test部分只有一个模块，我将spring-context-support也放在这吧

spring-test：spring测试，提供junit与mock测试功能
spring-context-support：spring额外支持包，比如邮件服务、视图解析等
　　它们的依赖关系

![alt text](Spring框架IOC注解与依赖注入技术/spring-framework-Test.png)

　　到这里，spring3的介绍就完了，看着这些图我相信你在maven中配置spring依赖时不会再混乱了

　　下面介绍spring4，与spring3结构基本相同，下面是官网给出的结构图

![alt text](Spring框架IOC注解与依赖注入技术/Spring4.png)

　　可以看到，图中去掉了spring3的struts，添加了messaging和websocket，其他模块保持不变，因此，spring4的jar有20个

spring-websocket：为web应用提供的高效通信工具
spring-messaging：用于构建基于消息的应用程序
　　它们的依赖关系

![alt text](Spring框架IOC注解与依赖注入技术/spring4-modules.png)

# 参考文献或转载相关：
原文链接：
https://blog.csdn.net/yitengtongweishi/article/details/86834733
https://www.cnblogs.com/ywlaker/p/6136625.html