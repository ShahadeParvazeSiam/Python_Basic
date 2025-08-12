# FROM CHATGPT


# # 1️⃣ Class (Blueprint)
# class Car:
#     # Class Attributes (সব গাড়ির জন্য একই)
#     wheels = 4

#     # Constructor (প্রতিটি গাড়ির জন্য আলাদা তথ্য)
#     def __init__(self, brand, color):
#         self.brand = brand    # Instance Attribute
#         self.color = color    # Instance Attribute

#     # Instance Method (গাড়ি যা করতে পারে)
#     def drive(self):
#         print(f"{self.brand} car is running... 🚗")

#     # Another Instance Method
#     def stop(self):
#         print(f"{self.brand} car is stoping...")

# # 2️⃣ Object (আসল গাড়ি)
# car1 = Car("Toyota", "Red")     # brand, color আলাদা
# car2 = Car("Tesla", "White")

# # 3️⃣ Attribute ব্যবহার
# print(car1.brand)   # Toyota
# print(car2.color)   # White
# print(car1.wheels)  # 4 (Class attribute)

# # 4️⃣ Method চালানো
# car1.drive()  # Toyota গাড়ি চলছে... 🚗
# car2.stop()   # Tesla গাড়ি থেমে গেছে.
#------------------------------------------------------------

# Encapsulation

# class Car:
#     def __init__(self, brand, speed):
#         self.brand = brand      # Public attribute
#         self.__speed = speed    # Private attribute (লুকানো)

#     # Public method - speed দেখা
#     def get_speed(self):
#         return self.__speed

#     # Public method - speed পরিবর্তন
#     def set_speed(self, new_speed):
#         if new_speed > 0:
#             self.__speed = new_speed
#         else:
#             print("Speed must be positive!")

# # অবজেক্ট তৈরি
# my_car = Car("Toyota", 100)

# # Public attribute দেখা
# print(my_car.brand)     # Toyota

# # Private attribute সরাসরি দেখা যাবে না
# # print(my_car.__speed)  # ❌ Error

# # Getter ব্যবহার করে দেখা
# print(my_car.get_speed())  # 100

# # Setter ব্যবহার করে পরিবর্তন
# my_car.set_speed(150)
# print(my_car.get_speed())  # 150

#------------------------------------------------------

# Inheritance

# # Parent Class
# class Car:
#     def __init__(self, brand, model, year, color):
#         self.brand = brand
#         self.model = model
#         self.year = year
#         self.color = color
#         self.speed = 0

#     def drive(self, speed):
#         self.speed = speed
#         print(f"{self.brand} {self.model} car is running at {self.speed} km/h")

#     def stop(self):
#         self.speed = 0
#         print(f"{self.brand} {self.model} car stoped")

#     def info(self):
#         print(f"car brand: {self.brand}")
#         print(f"model: {self.model}")
#         print(f"year: {self.year}")
#         print(f"color: {self.color}")

# # Child Class
# class ElectricCar(Car):
#     def __init__(self, brand, model, year, color, battery_capacity, battery_level):
#         super().__init__(brand, model, year, color)  # Parent-এর attribute নেয়া
#         self.battery_capacity = battery_capacity  # কিলোওয়াট ঘণ্টায়
#         self.battery_level = battery_level        # শতাংশে

#     def charge(self, amount):
#         self.battery_level += amount
#         if self.battery_level > 100:
#             self.battery_level = 100
#         print(f"{self.brand} {self.model} charging. Now battery level is :  {self.battery_level}%।")

#     def drive(self, speed):
#         if self.battery_level <= 0:
#             print(f"{self.brand} {self.model} battery is finished and car stoped.")
#         else:
#             super().drive(speed)  # Parent class থেকে drive method ব্যবহার
#             self.battery_level -= speed * 0.1  # স্পিড অনুযায়ী ব্যাটারি কমে
#             if self.battery_level < 0:
#                 self.battery_level = 0
#             print(f"After running ,the charge level: {self.battery_level:.2f}%")

#     def battery_info(self):
#         print(f"Battery capacity: {self.battery_capacity} kWh")
#         print(f"Present battery level: {self.battery_level:.2f}%")

# # অবজেক্ট তৈরি ও পরীক্ষা
# tesla = ElectricCar("Tesla", "Model S", 2022, "White", 100, 80)

# tesla.info()
# tesla.battery_info()
# tesla.drive(60)
# tesla.charge(15)
# tesla.stop()

# ------------------------------------------------------------------

# Polymorphism

# class Car:
#     def drive(self, speed):
#         print(f"Car is running at {speed} km/h")

# class ElectricCar(Car):
#     def drive(self, speed):
#         print(f"Electric car is running at {speed} km/h")

# # অবজেক্ট তৈরি
# car1 = Car()
# car2 = ElectricCar()

# # Polymorphism দেখাচ্ছি — একই method নাম, কিন্তু ভিন্ন কাজ
# car1.drive(80)    # গাড়ি 80 km/h গতিতে চলছে।
# car2.drive(80)    # ইলেকট্রিক গাড়ি 80 km/h গতিতে চলছে, ব্যাটারি রক্ষা করে চালাচ্ছে।

# -------------------------------------------------------------

# Abstraction

# # Abstraction - ব্যবহারকারীকে শুধু দরকারি তথ্য দেওয়া, ভেতরের জটিলতা লুকানো

# class Car:
#     def __init__(self, brand, speed):
#         self.brand = brand
#         self.__speed = speed  # private (লুকানো) attribute

#     # এই method-এর ভেতরে কীভাবে স্পিড চেক হচ্ছে, সেটা ইউজার জানে না
#     def show_details(self):
#         print(f"{self.brand} is running at {self.__speed} km/h.")

# # object তৈরি
# car1 = Car("Toyota", 120)
# car2 = Car("BMW", 180)

# # শুধু method ডাকলেই হবে, ভিতরে কীভাবে কাজ হচ্ছে তা জানা লাগবে না
# car1.show_details()  
# car2.show_details()


