class Node:
    def __init__(self,val):
        self.val=val 
        self.next=None
def iterate(head):
    temp=head
    while temp!=None:
        print(temp.val,end=" ")
        temp=temp.next
def reverseList(head):
    temp=head
    prev=None
    while temp!=None:
        front=temp.next
        temp.next=prev
        prev=temp
        temp=front
    return prev    
head=Node(1)
head.next=Node(3)
head.next.next=Node(5)
head.next.next.next=Node(7)
head.next.next.next.next=Node(9)
iterate(reverseList(head))
