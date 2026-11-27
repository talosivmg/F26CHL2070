
class Item:

    def __init__(self, obj):
        self._object = obj
        self._next = None
        self._prev = None

    def object(self):
        return self._object

    def next(self):
        if self._next is None:
            return self
        return self._next

    def prev(self):
        if self._prev is None:
            return self
        return self._prev

    def last(self):
        current = self

        while current._next is not None:
            current = current._next

        return current

    def append(self, obj):
        tail = self.last()

        new_item = Item(obj)

        tail._next = new_item
        new_item._prev = tail

        return new_item



# -----------------------------
# CREATE FIRST NODE
# -----------------------------

inventory = Item("A")

print("Created A")
print("inventory points to:", inventory.object())
print("memory address:", id(inventory))
print()

"""
# -----------------------------
# APPEND B
# -----------------------------

b = inventory.append("B")

print("Created B")
print("B memory:", id(b))

print("A next points to:", b.object())
print("A next memory:", id(inventory._next))
print()

# -----------------------------
# APPEND C
# -----------------------------

c = inventory.append("C")

print("Created C")
print("C memory:", id(c))
print()

# -----------------------------
# APPEND D
# -----------------------------

d = inventory.append("D")

print("Created D")
print("D memory:", id(d))
print()

# -----------------------------
# WALK THE LIST
# -----------------------------

current = inventory

print("Walking list from A:")
print()

while True:

    print("Node =", current.object())
    print("Memory =", id(current))

    print(
        "Previous =",
        current._prev.object() if current._prev else None
    )

    print(
        "Previous Memory =",
        id(current._prev) if current._prev else None
    )

    print(
        "Next =",
        current._next.object() if current._next else None
    )

    print(
        "Next Memory =",
        id(current._next) if current._next else None
    )

    print("-" * 40)

    if current._next is None:
        break

    current = current._next
"""