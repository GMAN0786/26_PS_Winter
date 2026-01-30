
city_num, road_num, target_distance, start_city = map(int,input().split())

all_road = []
min_val = []

for i in road_num:
    tgt = list(map(int,input().split()))
    all_road.append(tgt)
    if tgt[0] == start_city:
        min_val[]