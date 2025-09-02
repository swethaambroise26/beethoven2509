from product_manager import create_product,read_all,read_by_id
from product_manager import update,delete_by_id
from product import Product
def menu():
    message='''
The menu choices are
1-create Products
2-read all Products
3-read by Id
4-update
5-delete
6-exit/Logout
Your choice:'''
    choice=int(input(message))
    if choice==1:
        name=input('Name:')
        description=input('description:')
        category=input('Category:')
        tags=input('Tags:')
        stock=int(input('Stocks'))
        price=int(input('Price:'))
        id=None

        product=Product(id,name,description,category,tags,stock,price)

        create_product(product)
        print('Product created successfully')
    elif choice==2:
        products=read_all()
        print('Products:')
        for product in products:
            print(product)
    elif choice==3:
        id=int(input('ID:'))
        product=read_by_id(id)
        if product==None:
            print('Product not found')
        else:
            print(product)
    elif choice==4:
        id=int(input('ID:'))
        old_product=read_by_id(id)
        if old_product==None:
            print('Product not found')
        else:
            print(old_product)
            name=input('Name:')
            description=input('description:')
            category=input('Category:')
            tags=input('Tags:')
            stock=int(input('Stocks'))
            price=int(input('Price:'))
            new_product=Product(id,name,description,category,tags,stock,price)
            update(new_product)
            print("Product Updated Successfully")
    elif choice==5:
         id=int(input('ID:'))
         old_product=read_by_id(id)
         if product==-None:
            print('Product not found')
         else:
             print(old_product)
             if input('Are you sure to delete(y/n)?')=='y':
                 delete_by_id(id)
                 print("Product deleted successfully")
    return choice

def menus():
    print("Salary Management App")
    choice=menu()
    while choice!=6:
        choice=menu()
    print("Thank you for using the app")
'''create_salary(1000)
create_salary(3000)
create_salary(4000)
result_salaries= read_all()
for salary in result_salaries:
    print(salary)
print(read_by_salary(4000))
print(read_by_salary(8000))
print(salaries[read_by_salary(4000)])
update(8000,8500)
print(read_all())
delete_by_salary(1000)
print(read_all())
'''
menus()