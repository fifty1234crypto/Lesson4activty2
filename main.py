Amount =int(input("Please Enter Amount for Withdraw:"))
note_1 = Amount//100
note_2=(Amount %100)//50
note_3=(Amount%100)%50//10
print("notes of 100 NTD",note_1)
print("notes of 50NTD",note_2)
print("notes of 10 NTD",note_3)
