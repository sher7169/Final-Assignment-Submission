secret_number=3
number_of_count=0
guess_limit=4
while number_of_count<guess_limit:
    numb = input('enter number:')
    number_of_count+=1
    if int(numb)==secret_number:
        print('you won!')
        break
else:
        print('you lose!!')


