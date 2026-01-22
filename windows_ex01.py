jumsu = [90,80,65,90]
tot = 0
avg = 0.0


tot += jumsu[0]
tot += jumsu[1]
tot += jumsu[2]
tot += jumsu[3]

# avg = tot%4
print(tot)
# print(avg)

d = 4

avg = tot/d
print(avg)


# treeHit = 0
# while treeHit < 110:
#     treeHit = treeHit +1
#     print("나무를 %d번 찍었습니다." % treeHit)
#     if treeHit == 10:
#         print("나무 넘어갑니다.")


# coffee = 10
# money = 300
# while money:
#     coffee = coffee -1
#     if coffee == 0:
#         print("나무를 %d번 찍었습니다." % coffee)
#         continue
#     else:
#         print("나무 넘어갑니다.")
#         break










# test_list = ['one','two','three','abc']
# for i in test_list:
#     print(i,':',len(i))
#     if len(i) == 3:



#         continue 
    #단어의 길이가 3인 단어가 몇개인지 출력하세요.
    # count = 0
    # for i in test_list:
    #     print(i, ':', len(i))
    #     if len(i) == 3:
    #         count += 1
    # print("길이가 3인 단어 개수:", count)
    

test_list1 = [2,3,4,5,6,7,8,9]
test_list2 = [1,2,3,4,5,6,7,8,9]
for i in test_list1:

    for j in test_list2:
        print('구구단',i,'X',j,'=',i*j)





for b in range(2,10):
    for k in range(1,10):
        print('---구구단--- :',b,'X',k,'=',b*k )