# Constants
nodeCount = 0


def minimax(root):
    global nodeCount
    # setting to inf because idk if there's a max, will fix this if you need
    root.key = maxturn(root, float('-inf'), float('inf'))
    return nodeCount


def maxturn(root, a, b):
    global nodeCount
    # increment nodes touched
    nodeCount = nodeCount + 1
    # check if done searching
    if len(root.neighbor) == 0:
        return root.key
    # baseline for key
    root.key = float('-inf')
    for node in root.neighbor:
        # flip to min trun based
        tempMax = minturn(node, a, b)
        # max player makes a choice
        root.key = max(root.key, tempMax)
        # pruning method
        if tempMax >= b:
            break
        a = max(a, tempMax)
    return root.key


def minturn(root, a, b):
    global nodeCount
    # increment nodes touched
    nodeCount = nodeCount + 1
    # check if done searching
    if len(root.neighbor) == 0:
        return root.key
    # baseline for key
    root.key = float('inf')
    for node in root.neighbor:
        # flip to max trun based
        tempMin = maxturn(node, a, b)
        # min player makes a choice
        root.key = min(root.key, tempMin)
        # pruning method
        if tempMin <= a:
            break
        b = min(b, tempMin)
    return root.key
