trained = input('Are you trained on this platform? Y/N ').upper()
if trained == 'N':
    print('You must be trained on the platform before you fly NOGO')
elif trained == ('Y'):
    observer = input('Do you have a trained observer present? Y/N ').upper()
    if observer == 'N':
        print('You must have a trained observer to fly NOGO')
    elif observer == 'Y':
        clearance = input('Do you have clearance to fly? Y/N ').upper()
        if clearance == 'N':
            print('You must have clearance to fly NOGO')
        elif clearance == 'Y':
            location = input('Is the current location suitable for takeoff and landing? Y/N ').upper()
            if location == 'N':
                print('The location for takeoff and landing must be suitable. NOGO')
            elif location == 'Y':
                print('Pre flight checks passed. GO')


    