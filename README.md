# library_manager
A Python-based Library Management System using OOP concepts to manage books, magazines, and DVDs. Supports borrowing, returning, item availability tracking, type-specific late fee calculation, and exception handling for invalid operations.

1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?


   LibraryItem is abstract because it is a shared parent. Books, magazines and DVDs all have a title, an ID and availability, which are common behavior that lives in the parent. The late fee is different for each type, LibrartItem only requires late_fee() and leaves the calculation to each child.
   If DVD forgets to write late_fee(), DVD stays abstract & never gets as far as calling late_fee(). The missing method is caught when the object is created, which forces every item type to define its own fee rule.
   
2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

    Reading item.__available from outside the class fails with an AttributeError: 'Book' object has no attribute '__available', this happend because __available is private. The double underscore makes python rename it internally, so outside code cannot reach it with item.__available.
  is_available() is the public method for that check. It can read self.__available from inside the class. We use is_available() so availability stays encapsulated.  

3. What is the difference between LibraryItem.total_items and self.title?

 LibraryItem.total_items is a class attribute shared by every item, so it keeps running count of how many items have been created. self.title is an instance attribute stored on each object, so each book, magazine, or DVD can have its own title. After three items are created, total_items is 3 for all of them, while each object still has a different title.
