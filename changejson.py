import csv
import json
import numpy as np
import re

with open('movies.json','w') as jf:
    jf.write("[")
    reader = csv.reader(open('movies.csv','r',encoding='UTF-8').readlines()[1:])
    i = 0
    j = 0
    cnt = 0
    for row in reader:
        movieid = int(row[0])

        title = row[1]
        # 获取年份
        yearlist = re.findall("\((\d{4})\)", title)
        if len(yearlist):
            year = yearlist[0]
        else:
            year = ""
        if year != "":
            name = title[0:title.find(year)-1]
            name += title[title.find(year)+5:]
        else:
            name = title
        
        genres = row[2]
        # 处理风格 放入list
        genres_res = []
        while genres.find("|") != -1:
            genres_res.append(genres[:genres.find("|")])
            genres=genres[genres.find("|")+1:]
        if genres != "" :
            genres_res.append(genres)
        # 存入字典
        moviedict={}
        moviedict['movieId'] = movieid
        moviedict['title'] = name
        moviedict['year'] = year
        if len(genres_res):
            moviedict['genres'] = genres_res
        else:
            moviedict['genres'] = "(no genres listed)"

        # 判断id
        tag_list = []
        if i < 13176:
            readtag = csv.reader(open('toptags.csv').readlines()[i*5:i*5+1])
            for line in readtag:
                first = line[0]
            while( int(movieid) > int(first)):
                i = i + 1
                readtag = csv.reader(open('toptags.csv').readlines()[i*5:i*5+1])
                for line in readtag:
                    first = line[0]
        
        # 读入tags
        
            if int(movieid) == int(first):
                readtag = csv.reader(open('toptags.csv').readlines()[i*5:(i+1)*5])
                for tagrow in readtag:

                    tagdict ={}
                    tagdict['tagId'] = int(tagrow[1])
                    tagdict['relevance'] = tagrow[2]
                    tagdict['tagname'] = tagrow[3]
                    tag_list.append(tagdict)
        
                i = i + 1
        
        moviedict['tags'] = tag_list
        json_str = json.dumps(moviedict,indent=4)
        # print(json_str)
        if j == 0:              
            j = j + 1
        else:
            jf.write(',')

        jf.write(json_str)

        cnt = cnt + 1
        if cnt % 1000 == 0:
            print(cnt)
            print(json_str)
  
    jf.write(']')