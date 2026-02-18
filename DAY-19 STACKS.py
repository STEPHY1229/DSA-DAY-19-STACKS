# STACKS: IT IS A LINEAR DATA STRUCTURE, WHICH STORES IN A LIFO ORDER
'''insertion==>push()
   deletion==>pop()
   view==>peek(), [-1]
   stack full==> stack Overflow
   empty==>isempty()
   len()==> size of stack'''
   
   

# write a code to demonstarate STACK OPERATIONS.  
# write a code to take user-defined input to create a stack. 
# write a code to create a stack using a class and access the elements in  the Stack.
# write a code to reverse a string using a stack. 
# write a code to check an Expression to Balance.  
# write a code to perfoem Stack Empty in a Stack.   
# write a code to perform Stack Over-Flow in a Stack.   
   
   
   
# write a code to demonstarate STACK OPERATIONS.
'''stack=[]
stack.append(1)
stack.append(2)
stack.append(3)
stack.append(4)
stack.append(5)
print("Stak after Pushing:",stack)
deleted=stack.pop()
print("Stak after popping 1 time:",stack)
deleted=stack.pop()
print("Stak after popping 2 times:",stack)

print("Stack Element ready to be Popped:",stack[-1])
print("Remaining size of Stack:",len(stack))'''

# write a code to take user-defined input to create a stack
'''stack=[]
n=int(input("Enter the size of Stack:"))
for i in range(n):
   value=int(input("Enter a Value:"))
   stack.append(value)
print("Stack:",stack)
print("Pop:",stack.pop())
print("Stack:",stack)'''

# write a code to create a stack using a class and access the elements in the Stack

'''class stack:
   def __init__(self):
      self.stack=[]
   def push(self,value):
      self.stack.append(value)
   def pop(self):#just having a look so no need of attribute
      if len(self.stack)==0:
         return "Stack Empty....."
      return self.stack.pop()
   def peek(self):#just having a look so no need of attribute
      if len(self.stack)==0:
         return "Stack Empty....."
      return self.stack[-1]
   def display(self):
      return self.stack
   
s=stack()
s.push(2)
s.push(22)
s.push(222)
s.push(2222)
s.push(22222)
print("Stack:",s.display())
print("Poped Element:",s.pop())
print("Peek Element:",s.peek())'''


# write a code to reverse a string using a stack.
'''n=input("Enter a String:")
stack=[]
for ch in n:
   stack.append(ch)
rev=""
while stack:
   rev+=stack.pop()
   
print("Reversed String:",rev)'''

# write a code to check an Expression to Balance.
'''exp=input("Enter an Expression:")
stack=[]
balanced=True
for ch in exp:
   if ch in '([{':
      stack.append(ch)
   elif ch in ')]}':
      if not stack:
         balanced=False  
         break
      top=stack.pop()
      if (ch==')' and top!='(' or ch=='{' and top!='}' or ch=='[' and top!=']'):
          balanced=False
          break
if balanced and not stack:
   print("Balanced")
else:
   print("Not Balanced")'''
   
   
# write a code to perfoem Stack Empty in a Stack.
'''class stack:
   def __init__(self):
      self.stack=[]
   def is_empty(self):
      return len(self.stack)==0
   def pop(self):
      if self.is_empty():
         print("Stack Empty.....")
      else:
         print("Popped:",self.stack.pop())
         
s=stack()
s.pop()'''


# write a code to perform Stack Over-Flow in a Stack.

'''class stack:
       def __init__(self,size):
            self.stack=[]
            self.size=size
       def is_full(self):
            return len(self.stack)==self.size
       def push(self,value):
            if self.is_full():
                  print("Stack Over-Flow!!!!!")
            else:
                  self.stack.append(value)
                  print(value,"Pushed")

s=stack(4)
s.push(2)
s.push(22)
s.push(222)
s.push(2222)
s.push(22222)'''