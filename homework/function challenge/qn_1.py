# You have a numbers stored in a list as [1, -3, 0, 2, 0, 7, 10, 8, -1]. Write a function get_data(l, r, x) that find the sum of number from position l to r. If 0 lies in that given range it has to be replaced by value x.
# Example: if l = 2, r = 6 and x = 5 then sum of item from position 2 to 6 is 19. Since there are two zeros replacing it by 5 gives: 19 + 5 + 5 i.e. 29 as output.
my_list =  [1, -3, 0, 2, 0, 7, 10, 8, -1]
def get_data(l, r, x):
    sub_list = my_list[l:r+1].copy() #[0, 2, 0 ,7, 10]
    total = sum(sub_list) #19
    for item in sub_list:
        if item == 0:
            total = total + x
    return total
print(get_data(2, 6, 5))


#or
count_of_0 = sub_list.count(0)
return total + count_of_0 * x
print(get_data(2, 6, 5))
    
