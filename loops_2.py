# # for loop

# # for lop use in list

# nums = [1,2,3,4,5]

# for  val in nums:
#     print(val)



# for lop use in list


# tup = (1,2,3,4,5,6,7)

# for num in tup:
#     print(num)


# for loop with else:
# str = ("apnacollege")

# for char in str :
    # print(char)
# else :
    # print("END")    


for i in range(2, 20):
    count = 0
    for j in range(2, 20):
        # print(" i --------------- ", i)
        # print(" j --------------- ", j)
        # print(" count --------------- ", count)


        if i % j == 0:
            count +=1 

    if count < 2:
        print(" This is prime number ============== ", i)
