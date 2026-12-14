
class Car:
    def __init__(self, make, model, stickerPrice):
        self.make = make
        self.model = model
        self.stickerPrice = stickerPrice

    def discountPrice(self):
        price = self.stickerPrice * 0.90
        return price

    def displayCar(self):
        print('Make:', self.make)
        print('Model:', self.model)
        print('Sticker Price: $' + '{:,.2f}'.format(self.stickerPrice))
        print('Discount Price: $' + '{:,.2f}'.format(self.discountPrice()))


class Sportcar(Car):
    def sportWheels(self, option):
        self.wheels = option

    def sportEngine(self, option):
        self.engine = option

    def sportInterior(self, option):
        self.interior = option

    def updatedPrice(self):
        price = self.discountPrice()

        if self.wheels == 'Y':
            price = price + 1000

        if self.engine == 'Y':
            price = price + 3000

        if self.interior == 'Y':
            price = price + 2000

        return price


car1 = Car('Toyota', 'Camry', 30000)
car2 = Car('Honda', 'Accord', 35000)

sportcar1 = Sportcar('Ford', 'Mustang', 45000)
sportcar1.sportWheels('Y')
sportcar1.sportEngine('Y')
sportcar1.sportInterior('Y')

sportcar2 = Sportcar('Chevrolet', 'Camaro', 40000)
sportcar2.sportWheels('Y')
sportcar2.sportEngine('N')
sportcar2.sportInterior('N')


print('\nCar Information')
print('-' * 35)

car1.displayCar()

print()

car2.displayCar()


print('\nSportcar Information')
print('-' * 35)

print('\nSportcar 1')
sportcar1.displayCar()
print('Sport Wheels:', sportcar1.wheels)
print('Sport Engine:', sportcar1.engine)
print('Sport Interior:', sportcar1.interior)
print('Updated Price: $' + '{:,.2f}'.format(sportcar1.updatedPrice()))

print('\nSportcar 2')
sportcar2.displayCar()
print('Sport Wheels:', sportcar2.wheels)
print('Sport Engine:', sportcar2.engine)
print('Sport Interior:', sportcar2.interior)
print('Updated Price: $' + '{:,.2f}'.format(sportcar2.updatedPrice()))
