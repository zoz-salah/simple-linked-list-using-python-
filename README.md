
# Singly Linked List in Python

## Overview

This project implements a simple **Singly Linked List** in Python from scratch.
The implementation supports basic operations such as inserting at the beginning, deleting the first node, displaying the list, and searching for a value.

The goal of this project is educational, focusing on understanding how linked lists work internally without using built-in Python data structures.

## Features

* Insert a node at the beginning
* Delete the first node
* Display all nodes
* Search for a value
* Check if the list is empty

## Classes

### `node`

Represents a single node in the linked list.

* `data` stores the value
* `next` points to the next node

### `linkedlist`

Manages the linked list operations.

* `head` points to the first node in the list

## Supported Operations

* `insertbeg(value)`
* `deletefirst()`
* `display()`
* `search(key)`
* `isEmpty()`

## Example Usage

```python
ll = linkedlist()

ll.insertbeg(10)
ll.insertbeg(20)
ll.insertbeg(30)

ll.display()

print(ll.search(20))
print(ll.deletefirst())

ll.display()
```

## Output Example

```
30
20
10
True
30
20
10
```

## Concepts Covered

* Linked List structure
* Pointers and references
* Dynamic data structures
* Traversal algorithms

## Requirements

* Python 3.x



قول بس ✨
