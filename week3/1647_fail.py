
home_num, road_num = map(int,input().split())

all_road = [[-1 for col in range(home_num+1)] for row in range(home_num+1)]
result = []
result_cost = 0


for i in range(road_num):
    rt_from, rt_to, cost = map(int,input().split())
    all_road[rt_from][rt_to] = cost

result.append(0)

while not(len(result) == home_num):
    tmp_target = 0
    min_cost = 1001
    for i in result:
        for target in all_road[i]:
            if all_road[i].index(target) not in result:
                if not (target == -1):
                    if min_cost > target:
                        min_cost = target
                        tmp_target = all_road[i].index(target)

    if not min_cost == 1001:
        result.append(tmp_target)
        result_cost += min_cost

for re in result:
    print(re)
print(result_cost)