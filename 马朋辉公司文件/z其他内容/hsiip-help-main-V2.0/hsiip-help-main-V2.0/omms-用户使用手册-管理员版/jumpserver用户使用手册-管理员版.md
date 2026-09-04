参考连接

https://www.jumpserver.org/video.html

# 一、jumpserver介绍

​      JumpServer是广受欢迎的开源堡垒机，是符合4A规范(包含认证Authentication、授权Authorization、账号Accounting和申计Auditing)的运维安全审计系统。JumpServer的后端技术栈为 Python/Django,前端技术栈为 Vue,js/Element Ul, 遵循 Web 2.0 规范。
与传统堡垒机相比，JumpServer采用了分布式架构设计，可灵活扩展、水平扩容。JumpServer还采用了领先的容器化部署方式，并且提供体验极佳的纯浏览器化WebTerminal。产品交互界面美观、用户体验优异，同时支持管理多种资产类型，满足企业在数字经济时代下的运维安全审计需求。针对企业用户等级保护的要求，JumpServer 堡垒机已经获得公安部颁发的“计算机信息系统安全专用产品销售许可证”，助力企业快速构建身份鉴别、访问控制、安全审计等方面的能力，为企业通过等级保护评估提供有效支持。

# 二、后台管理模块功能

## 2.1 控制台

## 2.1.1用户管理

### 2.1.1.1 用户列表

![image-20241014143332100](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014143332100.png)

列出jumpserver所有用户，可以对用户进行创建，禁用，激活，删除，更新，复制操作

### 2.1.1.2 用户组

![image-20241014143446276](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014143446276.png)

可以将多个用户创建为一个用户组，可以对用户组进行创建，更新及删除操作

## 2.1.2资产管理

### 2.1.2.1 资产列表

![image-20241014143700399](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014143700399.png)

管理资产，可以进行资产的创建，更新及删除操作

**创建资产**

![image-20241014145458902](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014145458902.png)

选择该资产的分类



### 2.1.2.![image-20241014145536200](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014145536200.png)

填写资产的基本信息进行提交

### 2 网域列表

![image-20241014145951166](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014145951166.png)



### 2.1.2.3 平台列表

![image-20241014150004017](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014150004017.png)

进行平台的创建，更新，删除操作

## 2.1.3账号管理

### 2.1.3.1 账号列表

![image-20241014150148281](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014150148281.png)



资产的账号管理，可以对已添加的资产的登录账号进行创建，更新，删除操作

### 2.1.3.2 账号模板

可以创建资产登录账号的模板，在为资产添加登录账号时，可以选择账号模板里的账号

## 2.1.4 授权管理

#### 2.1.4.1 资产授权

![image-20241014151202107](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014151202107.png)



创建资产的访问权限，控制该资产可以由哪个用户或者哪个用户组访问，以及用户登录该资产后可以进行哪些操作，可以对资产规则进行创建，更新，删除等操作

#### 2.1.4.2 访问控制-命令过滤

创建，更新，删除命令过滤规则，可以控制用户登录资产后不能执行哪些操作命令

## 2.1.5 其他

#### 2.1.5.1 标签列表

![image-20241014151647622](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014151647622.png)

标签的列表，可以进行标签的创建，更新，删除操作

## 2.2 工作台

### 2.2.1 连接资产

![image-20241014160902562](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014160902562.png)

这里显示当前登录系统的用户可以连接的资产，点击后边的连接按钮可以通过web终端控制台登录资产

### 2.2.2 文件传输

![image-20241014161015028](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014161015028.png)

选中某个资产后，可以将本地文件上传至该资产系统中

### 2.2.3 文件管理

![image-20241014161101609](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014161101609.png)

登录某资产后，如果有文件上传下载删除的权限，那么可以管理该资产上的文件

## 2.3审计台

### 2.3.1会话审计

#### 2.3.1.1 会话记录

![image-20241014161233778](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014161233778.png)

在线会话：显示当前哪些用户正在连接哪些资产

![image-20241014161309147](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014161309147.png)

历史会话：显示曾经哪些用户连接过哪些资产

#### 2.3.1.2 会话命令

![image-20241014161401909](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014161401909.png)

显示哪些用户在哪些资产上执行过哪些命令

#### 2.3.1.3 文件传输

![image-20241014161428949](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014161428949.png)

显示哪些用户在哪些资产上对哪些文件执行了哪些操作

#### 2.3.1.4 在线用户

![image-20241014161501795](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014161501795.png)

显示当前正在登录系统的用户

### 2.3.2 日志审计

#### 2.3.2.1 登录日志

![image-20241014161544020](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014161544020.png)

显示历史上登录过系统的用户信息及登录状态和登录日期

#### 2.3.2.2 改密日志

![image-20241014161635059](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014161635059.png)

显示用户修改密码的记录

#### 2.3.2.3 操作日志

![image-20241014161716051](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014161716051.png)

显示系统上的用户登录系统后执行了哪些操作

#### 2.3.2.4 作业日志

![image-20241014161749466](C:\Users\Administrator\AppData\Roaming\Typora\typora-user-images\image-20241014161749466.png)

显示系统用户在该后台上执行了哪些任务