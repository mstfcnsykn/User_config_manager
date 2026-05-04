
test_settings = {
    'theme': 'light',
    'language': 'english',
    'notifications': 'disabled',
}



def add_setting(settings, key_val):

    #create a new dictionary with the key-value pair to be added, converting the key to lowercase for case-insensitive comparison
    parameters = {}
    parameters[key_val[0].lower()] = key_val[1].lower() 
    
    #set to store the existing keys in the settings dictionary
    existing_keys = settings.keys() 
    
    #check if the key already exists in the settings dictionary
    for key in parameters.keys():
        if key in existing_keys: 
            return f'Setting \'{key}\' already exists! Cannot add a new setting with this name.' 
            break
        else:
            settings.update(parameters) #if the key does not exist, update the settings dictionary with the new key-value pair
            return f'Setting \'{key}\' added with value \'{parameters[key]}\' successfully!'
    
    
def update_setting(current_settings, key_val):
    parameters = {}
    parameters[key_val[0].lower()] = key_val[1]
    for key in parameters.keys():
        if key in current_settings.keys():
            current_settings.update(parameters) #if the key exists, update the settings dictionary with the new value
            return f'Setting \'{key}\' updated to value \'{parameters[key]}\' successfully!'
        else:
            return f'Setting \'{key}\' does not exist! Cannot update a non-existing setting.'

   
def delete_setting(current_settings, key):
    key = key.lower()  #convert the key to lowercase 

    #if the key exists, delete the key-value pair from the settings dictionary
    if key in current_settings.keys():
        del current_settings[key] 
        return f'Setting \'{key}\' deleted successfully!'   
    else: 
        return f'Setting \'{key}\' not found! Cannot delete a non-existing setting.'


def view_settings(current_settings):
    if not current_settings: #check if the settings dictionary is empty
        return 'No settings found.'
    lines = ['Current User Settings:']
    for key, value in current_settings.items():
        lines.append(f'{key.capitalize()}: {value.lower()}') #format the settings as a list of key-value pairs
    return '\n'.join(lines) + '\n'



#add_setting(test_settings, ('theme', 'dark'))
#update_setting(test_settings, ('theme', 'dark'))
#delete_setting(test_settings, ('sensitivity'))
print(view_settings(test_settings))