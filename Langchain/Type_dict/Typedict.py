from typing import TypedDict
class person(TypedDict):
    name : str
    age = int
    height = float


# obj: person = {
        # 'name' : 'fawadullah',
#         'age' : 20,
#         'hieght' : 7.1
#     }

# print(obj)

obj: person = {
        'name' : 'fawadullah',
        'info':{

            'age':21,
            'experience':1,
            'education':'fsc',
        }
}
    

print(obj)