def solution(edges):
    answer = [0,0,0,0]
    out_edge = {}
    in_edge = {}

    for edge in edges:
        a, b = edge
        if a not in out_edge:
            out_edge[a] = [b]
        else:
            out_edge[a].append(b)
        
        if b not in in_edge:
            in_edge[b] = [a]
        else:
            in_edge[b].append(a)

    for node in out_edge.keys():
        if len(out_edge[node]) >= 2 and node not in in_edge.keys():
            start_node = node

    # print(start_node)
    # start_node = 4
    stick = 0
    donut = 0
    eight = 0
    visited = {start_node}
    
    for substartnode in out_edge[start_node]:
        stack = [substartnode]
        cnt = 1
        edge = 0
        while stack:
            # print(stack)
            current_node = stack.pop()
            
            if current_node not in visited:
                visited.add(current_node)
                if current_node in out_edge.keys():
                    for nextnode in out_edge[current_node]:
                        if nextnode not in visited:
                            stack.append(nextnode)
                            cnt += 1
                            edge += 1
                        else:
                            edge += 1
            else:
                return

        # print(substartnode, cnt, edge)
        if cnt - 1 == edge:
            stick += 1
        elif cnt == edge:
            donut += 1
        else:
            eight += 1

    answer = [start_node, donut, stick, eight]
    return answer