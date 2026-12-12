# Challenge #107 [easy] All Possible Decodings
# http://redd.it/122c4t

letters = ' abcdefghijklmnopqrstuvwxyz'
numbers = '85121215'

def decode(number="", output=""):
    if len(number) == 0:
        print(output)
    else:
        if int(number[:1]) in range(1,10):
            decode(number[1:], output + letters[int(number[:1])])
        if len(number) > 1 and int(number[:2]) in range(1,28):
            decode(number[2:], output + letters[int(number[:2])])

decode(numbers)
