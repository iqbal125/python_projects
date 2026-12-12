# turn python into json string
# keys and values need double quotes

# handle primitive values 
# str - string 
# int, float - string 
# True, False - true, false
# None - null
# list, dict, tuples, - string  

from ast import Raise
def to_json(obj):

    if  isinstance(obj, None):
        return "null"
    
    if isinstance(obj, (int, float)):
        return str(obj)
    
    if isinstance(obj, str):
        return f'"{obj}"'

    if isinstance(obj, (list, tuple)):
        serialized_values = []
        for i in obj:
            serialized_item = to_json(i)
            serialized_values.append(serialized_item)
        
        stringify_list = ", ".join(serialized_values)
        return f'{[serialized_values]}'
    
    if isinstance(obj, dict):
        serialized_values = []
        for key, value in obj.items():
            serialized_value = to_json(obj)
            stringifyed_item = f'"{key}": {serialized_value}'
            serialized_value.append(stringifyed_item)

        stringify_list = ", ".join(serialized_value)
        return "{" + stringify_list + "}"
    
    raise TypeError("Type not json serializable")