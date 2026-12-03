from collections import defaultdict, deque


def topological_sort(graph, indegree, size):
    queue = deque(i for i in range(size) if indegree[i] == 0)
    result = []

    while queue:
        node = queue.popleft()
        result.append(node)

        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)

    return result if len(result) == size else []


def sort_items(n, m, group, before_items):
    # Give every ungrouped item its own unique group.
    for i in range(n):
        if group[i] == -1:
            group[i] = m
            m += 1

    group_graph = defaultdict(list)
    item_graph = defaultdict(list)
    group_indegree = [0] * m
    item_indegree = [0] * n

    # Build the item and group dependency graphs.
    for item in range(n):
        for previous in before_items[item]:
            if group[previous] == group[item]:
                item_graph[previous].append(item)
                item_indegree[item] += 1
            else:
                group_graph[group[previous]].append(group[item])
                group_indegree[group[item]] += 1

    # Sort groups and items independently.
    sorted_groups = topological_sort(
        group_graph, group_indegree, m
    )
    if not sorted_groups:
        return []

    sorted_items = topological_sort(
        item_graph, item_indegree, n
    )
    if not sorted_items:
        return []

    # Collect sorted items by their groups.
    items_by_group = defaultdict(list)
    for item in sorted_items:
        items_by_group[group[item]].append(item)

    answer = []
    for g in sorted_groups:
        answer.extend(items_by_group[g])

    return answer


def main():
    # Input format:
    # Line 1: n m
    # Line 2: n group values
    # Next n lines: dependencies for each item.
    # Enter -1 on a line if an item has no dependencies.
    n, m = map(int, input().split())
    group = list(map(int, input().split()))

    before_items = []
    for _ in range(n):
        dependencies = list(map(int, input().split()))
        if dependencies == [-1]:
            dependencies = []
        before_items.append(dependencies)

    result = sort_items(n, m, group, before_items)
    print(*result) if result else print("[]")


if __name__ == "__main__":
    main()
