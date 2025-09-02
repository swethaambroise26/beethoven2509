#id,name,description,category,tags,stock,price
class Product:
    def __init__(self,id,name,description,category,tags,stock,price):
        self.id= id
        self.name=name
        self.description=description
        self.category=category
        self.tags=tags
        self.stock=stock
        self.price=price
    def __str__(self):
        return f'[id={self.id},name={self.name},description={self.description},category={self.category},tags={self.tags}stock={self.stock},price={self.price}]'
    def __repr__(self):
        return self.__str__()
    
mobile_samsung=Product(101,'Samsung Galaxy','Amazing Quality of Image with high resolution','mobile','electronics,smart phones, android phones',10,2100)

print(mobile_samsung)
mobile_vivo=Product(description="High Speed Battery",name="Vivo Y21",category="mobile",id=102,tags="mobiles,electronics,smart phones,android phones",stock=20,price=3000)
print(mobile_vivo)