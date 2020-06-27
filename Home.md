Welcome to the GopLE wiki!

# Our book

- https://shimo.im/docs/j3jT8HT3RxGpWtRd/ 《方案提交设计》，可复制链接后用石墨文档 App 或小程序打开

# MongoDB

## MongoDB Architecture

<img src="./home-img/mongodbarchitecture.png">

## 安装

[Windows 平台安装 MongoDB](https://docs.mongodb.com/manual/tutorial/install-mongodb-on-windows/)

1. 版本选择

    <img src="./home-img/mongodb.png" width=50%>

2. 选择`Complete setup` / `Custom setup`
   
   - Custom setup

        <img src="./home-img/custom.png" width=50%>
        
3. set up MongoDB as a Windows service 将MongoDB安装为Windows服务

    <img src="./home-img/mongodbwindowsservice.png" width=50%>

4. Install MongoDB Compass
   
   <img src="./home-img/mongodbcompass.png" width=50%>

5. 从Windows服务删除
   - 以管理员方式打开Windows command prompt/interpreter (cmd.exe)，输入命令`sc.exe delete MongoDB`

## 启动

如果前面已经将MongoDB安装为Windows服务，则进行如下操作
- 转到`C\Program Files\MongoDB\Server\4.2\bin\`目录，然后双击mongo.exe
- MongoDB的配置文件为`<install directory>\bin\mongod.cfg`
- Add MongoDB binaries to the System PATH：将`C:\Program Files\MongoDB\Server\4.2\bin`添加至环境变量

或者以管理员的方式打开命令行，输入`"C:\Program Files\MongoDB\Server\4.2\bin\mongo.exe"`

**如果不在自己机器上安装mongodb，可以考虑使用cloud mongodb**

## 数据库连接

- 创建数据目录：MongoDB将数据目录存储在 db 目录下。~~但是这个数据目录不会主动创建，我们在安装完成后需要创建它，然后再其中创建数据库和日志文件的目录。~~(可以在安装的时候选择，安装完成后同目录下会出现data和log目录)
  - 在E盘根目录创建Mongodb目录，在该目录下data目录，在data目录下创建db目录和log目录

    <img src="./home-img/directory.png" width=50%>
- 启动数据库`"E:\Program Files\MongoDB\Server\4.2\bin\mongod.exe" --dbpath="E:\Mongodb\data\db"`
  正确运行显示如下：

  <img src="./home-img/mongodblistening.png">

- 连接数据库：要将mongo.exe shell连接到MongoDB实例，请打开另一个具有管理权限的命令解释器，然后运行："E:\Program Files\MongoDB\Server\4.2\bin\mongo.exe"

    <img src="./home-img/testconnection.png">

## 创建数据库

```
# 如果数据库不存在，则创建数据库，否则切换到指定数据库
use DATABASE_NAME
```

### Compass可视化

在New Connection下选择Fill in connection fields individually

<img src="./home-img/newconnection.png" width=50%>

### 数据库建表



### 数据导入

#### csv格式数据导入

```
use gopleall

mongoimport --db gopleall --collection tagrelevance --type csv --headerline --ignoreBlanks --file E:/all-data/genome-scores.csv

# --type csv：文件类型，这里是 csv；
# --headerline：这个参数很重要，加上这个参数后创建完成后的内容会以 CSV 第一行的内容为字段名；
# --ignoreBlanks：这个参数可以忽略掉 CSV 文件中的空缺值；
# --file: csv文件的路径
```

重新命名成
- tagrelevance
- tags
- links
- movies
- ratings
- usertags
- users

### 功能实现

#### json数据导入

.\mongoimport.exe --db gopleall --collection jsontest1 --jsonArray C:\Users\65476\Desktop\res1.json

# MongoDB - Atlas

https://docs.atlas.mongodb.com/

连接界面

<img src="./home-img/mongodbatlas.png">

<img src="./home-img/atlas-connection.png">

### MQl - Mongodb 查询语言



### Django - Models

- [Django model字段类型清单](https://www.cnblogs.com/lhj588/archive/2012/05/24/2516040.html)


```
import re

regex = re.compile('.*love.*',re.IGNORECASE)
movie = Movies.objects(title=regex).order_by("-rating")

movie_genres = Movies.objects(genres="xxx").order_by("-rating")
```


#### emoji out-of-the-box experience

- https://emojipedia.org/
- https://getemoji.com/
