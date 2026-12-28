import json

test_cases = [
    {
        'id': 'TC_001',
        'title': 'Verify successful login',
        'preconditions': 'User should be registered',
        'steps': [
            'Open the application',
            'Enter valid credentials',
            'Click on login button'
        ],
        'expected_result': 'User should be logged in successfully'
    },
    {
        'id': 'TC_002',
        'title': 'Verify login with invalid password',
        'preconditions': 'User should be registered',
        'steps': [
            'Open the application',
            'Enter valid username',
            'Enter invalid password',
            'Click on login button'
        ],
        'expected_result': 'Invalid credentials error should be displayed'
    },
    {
        'id': 'TC_003',
        'title': 'Verify login with empty fields',
        'preconditions': 'Login page should be accessible',
        'steps': [
            'Open the application',
            'Leave username and password empty',
            'Click on login button'
        ],
        'expected_result': 'Required field validation should be displayed'
    }
]

# Saving the array of dictionaries
with open('test_cases.json', 'w') as f:
    json.dump(test_cases, f, indent=2)

print('Data saved successfully!')

# Loading the data
with open('test_cases.json', 'r') as f:
    loaded_data = json.load(f)

# Displaying all test cases
for test in loaded_data:
    print('\nID:', test['id'])
    print('Title:', test['title'])
    print('Preconditions:', test['preconditions'])
    print('Steps:', test['steps'])
    print('Expected Result:', test['expected_result'])