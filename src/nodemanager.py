class Node:
    def __init__(self, initial):
        self._value = initial
        self.changed = False

    @property
    def v(self):
        return self._value

    @v.setter
    def v(self, new_val):
        if new_val != self._value:
            self._value = new_val
            self.changed = True

    def reset(self):
        self.changed = False

class NodeManager:
    def __init__(self):
        self.state = []          # list of Node instances
        self.state_index = 0

    def reset(self):
        self.state_index = 0
        for node in self.state:
            node.reset()

    def useState(self, default=None):
        index = self.state_index

        # Initialize Node if needed
        if index >= len(self.state):
            self.state.append(Node(default))

        node = self.state[index]
        self.state_index += 1
        return node
