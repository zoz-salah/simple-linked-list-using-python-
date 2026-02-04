class node:
    def __init__(self, d):
        self.data = d
        self.next = None

    def displayNode(self):
        print(self.data)



class linkedlist:
    def __init__(self):
        self.head = None

    def isEmpty(self):
        return self.head is None

    def insertbeg(self, val):
        newnode = node(val)
        newnode.next = self.head
        self.head = newnode

    def deletebeg(self):
        if self.isEmpty():
            print("list is empty")
        else:
            firstnode = self.head
            self.head = self.head.next 
            return firstnode.data

    def display(self):
        currentnode = self.head
        while currentnode != None:
            currentnode.displayNode()
            currentnode = currentnode.next

    def search(self, key):
        currentnode = self.head
        while currentnode != None:
            if currentnode.data == key:
                return True
            currentnode = currentnode.next
        return False




def main():
    pass
    ll = linkedlist()
    ll.insertbeg(10)
    ll.insertbeg(20)
    ll.insertbeg(30)

    ll.display()
    
    print(ll.deletebeg())
    ll.display()
                   
    

main()
