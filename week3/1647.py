import sys
input = sys.stdin.readline

home_num, road_num = map(int,input().split())
all_road = []
result = [1]
result_cost = []

for i in range(road_num):
    all_road.append(list(map(int,input().split())))

all_road.sort(key=lambda x: x[2])

while not(len(result)==home_num):
    tmp = 0
    tmp_cost = 1001
    for road in all_road:
        if (road[0] in result) and (road[1] not in result):
            if(road[2]<tmp_cost):
                tmp = road[1]
                tmp_cost = road[2]
    result.append(tmp)
    result_cost.append(tmp_cost)
result_cost.pop()
print(sum(result_cost))
