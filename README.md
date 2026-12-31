# Campus-Library-Manager

**Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?**

->Ans: LibraryItem is abstract so that any number of items classes can be created and thier object can be used for library but the instance of Library cant be created. If DVD forgets to implement late_fee() method, it will throw error while creating object.

**What happens when you read item.__available from outside the class, and why do we use is_available() instead?**

->Ans: when we read item.__available from outside the class, it will throw Attribute error because it is private attribute and cant be accessed by object. To access the __available attribute we need is_available() method.

**What is the difference between LibraryItem.total_items and self.title?**

->Ans: LibraryItem.total_items is a class attribute and shared by all objects where as self.title is different for each object.
