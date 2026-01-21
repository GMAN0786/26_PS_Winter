import sys
input = sys.stdin.readline

queue = []

def handle(str, result):
    tmp = str.split()
    var = 0
    if (len(tmp)==2):
        command = tmp[0]
        var = int(tmp[1])
    else:
        command = tmp[0]
    match command:
        case 'push':
            queue.append(var)
        case 'size':
            result.append(len(queue))
        case 'empty':
            if(len(queue)==0):
                result.append(1)
            else:
                result.append(0)
        case 'front':
            if(len(queue)==0):
                result.append(-1)
            else:
                result.append(queue[0])
        case 'back':
            if (len(queue) == 0):
                result.append(-1)
            else:
                result.append(queue[-1])
        case 'pop':
            if (len(queue) == 0):
                result.append(-1)
            else:
                result.append(queue.pop(0))


cnt = int(input())
result = []

for i in range(cnt):
    cmd = input()
    handle(cmd, result)

for j in result:
    print(j)

