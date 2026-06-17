import json

d = {
    "name" : "Oscar",
    "age" : 11,
    "gender" : "男"
}

print(str(d))

s = json.dumps(d, ensure_ascii=False)
print(s)

l = [
    {
        "name" : "Oscar",
        "age" : 11,
        "gender" : "男"
    },
    {
        "name" : "David",
        "age" : 12,
        "gender" : "男"
    },
    {
        "name" : "meiemi",
        "age" : 1,
        "gender" : "女"
    }
]

m = json.dumps(l, ensure_ascii=False)
print(m)


json_str = '{ "name" : "Oscar",  "age" : 11,  "gender" : "男"}'
json_array_str = '[{"name" : "Oscar", "age" : 11,  "gender" : "男"},{"name" : "David", "age" : 12, "gender" : "男"},{"name" : "meiemi", "age" : 1, "gender" : "女"}]'

res_dict = json.loads(json_str)
print(res_dict, type(res_dict))

res_list = json.loads(json_array_str)
print(res_list, type(res_list))