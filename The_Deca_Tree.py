# In the Deca Forest, grow the Deca Trees.

# On each Deca Tree, a trunk has 10 branches.

# On each branch, there are 10 twigs.

# On each twig, there are 10 leaves.

# Unfortunately, the Deca Forest is becoming wildly overgrown and is endangering the local wildlife. You must add methods to the tree object so that the woodcutter can remove parts of a tree as follows, where n is a positive integer:

# chop_trunk(n)     will remove n trunks
# chop_branch(n)    will remove n branches
# chop_twig(n)      will remove n twigs
# chop_leaf(n)      will remove n leaves
# Make sure that when you remove any part of the tree, you also remove all the smaller parts attached to it. e.g. if you remove a twig you must also remove 10 leaves from the tree object. The woodcutter's aim is to trim back this forest, so he will try to remove as much of the tree as possible each time he chops.

# Conversely, when you remove a smaller part, you do not need to remove the larger parts it is attached to - for example you could pick off all the leaves from a tree and the number of twigs, branches and trunks would be unaffected.

# The tree cannot have a negative number of trunks, branches, leaves or twigs. That would be highly unnatural.

# You must also add a method 'describe' that allows the Deca Forest tourguides to describe each tree. It should describe the tree in the following format:

# "This tree has a trunks, b branches, c twigs and d leaves."

# (where a, b, c and d are integer values)

# Your methods will be tested for trees with varying numbers of trunks and for removing random numbers of leaves, twigs, branches and trunks. The test will use only positive integers for these values.

# For more information on JS objects, take a look here


class Tree:
    def __init__(self, trunks):
        self.trunks = trunks
        self.branches = trunks * 10
        self.twigs = trunks * 100
        self.leaves = trunks * 1000
    
    def chop_trunk(self, n):
        n = min(n, self.trunks)
        self.trunks -= n
        self.branches = max(0, self.branches - n * 10)
        self.twigs = max(0, self.twigs - n * 100)
        self.leaves = max(0, self.leaves - n * 1000)
    
    def chop_branch(self, n):
        n = min(n, self.branches)
        self.branches -= n
        self.twigs = max(0, self.twigs - n * 10)
        self.leaves = max(0, self.leaves - n * 100)
    
    def chop_twig(self, n):
        n = min(n, self.twigs)
        self.twigs -= n
        self.leaves = max(0, self.leaves - n * 10)
    
    def chop_leaf(self, n):
        n = min(n, self.leaves)
        self.leaves -= n
    
    def describe(self):
        return f"This tree has {self.trunks} trunks, {self.branches} branches, {self.twigs} twigs and {self.leaves} leaves."