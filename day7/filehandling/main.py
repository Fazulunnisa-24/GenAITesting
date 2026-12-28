import json

test_cases={
    'id':'TC_001',
    'title':'Verifying login Successful',
    'preconditions':'User should be registered',
    'steps':[
        'Open the application',
        'Enter valid credentials',
        'Click on login button'
    ],
    'expected_result':'User should be logged in successfully'
}

with open('test_cases.json', 'w') as f:
    json.dump(test_cases, f,indent=2)
print('Data is Saved Sucessfully!')

#loading the data
with open('test_cases.json','r') as f:
    loaded_data=json.load(f)

print('ID :',loaded_data['id'])
print('Title :',loaded_data['title'])
