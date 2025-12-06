def VowelConstDifference(s):
    vowels = {'a', 'e', 'i', 'o', 'u'}
    countVowel = 0
    countConsonant = 0
    result = []

    for i in range(len(s)):
        if s[i] in vowels:
            countVowel += 1
        else:
            countConsonant  += 1

        diff = abs(countVowel - countConsonant )
        result.append(diff)

    return result

s1 = "geek"
print(VowelConstDifference(s1)) 

