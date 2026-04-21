# Pre-order traversal
def pre_order(node: 'Node'):
    output = []
    probe = node

def pre_order(node: 'Node'):
    output = []
    def rec(node):
        nonlocal output
        if not node:
            return
        output.append(node.data)
        rec(node.left)
        rec(node.right)
    rec(node)
    return output
# In-order traversal
def in_order(node):
    output = []
    def rec(node):
        nonlocal output
        if node is None:
            return
        rec(node.left)
        output.append(node.data)
        rec(node.right)
    rec(node)
    return output


# Post-order traversal
def post_order(node):
    output = []
    def rec(node):
        nonlocal output
        if not node:
            return
        rec(node.left)
        rec(node.right)
        output.append(node.data)
    rec(node)
    return output
