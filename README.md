# 📘 OOP Assignment – Classes, Inheritance & Polymorphism  

This project demonstrates **Object-Oriented Programming (OOP)** concepts in Python.  
It covers:  
- Class creation  
- Attributes & methods  
- Constructors (`__init__`)  
- Inheritance  
- Encapsulation (private attributes)  
- Polymorphism  

---

## 🚀 Assignment 1: Design Your Own Class  

We designed a **Smartphone** class that inherits from a base class **Device**.  

### Features  
- **Attributes**: brand, model, storage, battery (private).  
- **Methods**:  
  - `make_call(number)` → Simulates calling a number.  
  - `browse_internet()` → Simulates browsing.  
  - `get_battery()` → Shows remaining battery (encapsulation).  
  - `device_info()` → Displays brand and model.  

### Example Code  
```python
phone1 = Smartphone("Apple", "iPhone 15", "256GB", 85)
phone2 = Smartphone("Samsung", "Galaxy S24", "512GB", 72)

phone1.make_call("+123456789")
phone2.browse_internet()

print(phone1.get_battery())
print(phone2.device_info())
