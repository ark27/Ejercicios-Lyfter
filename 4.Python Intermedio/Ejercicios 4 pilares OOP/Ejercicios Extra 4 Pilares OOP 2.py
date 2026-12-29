from abc import ABC, abstractmethod

class User(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def get_role(self):
        pass

    @abstractmethod
    def has_permission(self,permission):
        pass

class AdminUser(User):

    def get_role(self):
        return "Administrator"

    def has_permission(self, permission):
        return True

class RegularUser(User):

    def get_role(self):
        return "Regular User"

    def has_permission(self, permission):
        if permission.lower().strip() == "read":
            return True    
        else:
            return False

        
def main ():
    user1 = AdminUser("Daniel")
    user2 = RegularUser("Trazy")

    print("Usuario 1: ")
    print(user1.get_role())
    print(f"permission to Read: {user1.has_permission("Read")}")
    print(f"permission to Write: {user1.has_permission("Write")}")
    print(f"permission to Delete: {user1.has_permission("Delete")}")
    print(f"permission to Replace: {user1.has_permission("Replace")}")
    print()

    print("Usuario 2: ")
    print(user2.get_role())
    print(f"permission to Read: {user2.has_permission("Read")}")
    print(f"permission to Write: {user2.has_permission("Write")}")

if __name__ == "__main__":
    main()    