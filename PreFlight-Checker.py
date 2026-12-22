def ask(question):
    while True:
        answer = input(question).upper()
        if answer == 'Y' or answer == 'N':
            return answer
        print('Please type Y or N')

def preflight():
    if ask('Are you trained on this platform? Y/N ') == 'N':
        print('NOGO: you must be trained on the platform before you fly.')
        return
    
    if ask('Do you have a trained observer present? Y/N ') == 'N':
        print('NOGO: You must have a trained observer with you to fly.')
        return
    
    if ask('Do you have clearance to fly? Y/N ') == 'N':
        print('NOGO: You need clearance before you can fly.')
        return
    
    if ask('Is your current location suitable for both takeoff and landing? Y/N ') == 'N':
        print('NOGO: The location must be suitable.')
        return
    
    print('Pre-flight checks passed. GO')

preflight()




    