text = "ein mann ein daemon und ein gott treffen sich an der grenze einer bleibt einer geht und einer trifft seine letzte entscheidung"
#word = "mann"
code = "qwertzuiopasdfghjklyxcvbnm"
#code = "qetuoadgjlycbmwrzipsfhkxvn"


print (text[2])

print (text.split(" "))


def encodeword(word,code):
    encryptedword = ""
    for i in range (0,len(word)):
        oldletter = word[i]
        pos = code.find(oldletter)
        if pos != -1:
            newpos = (pos+i+1)%26
            encryptedword += code[newpos]
    return encryptedword


def decodeword(word,code):
    decryptedword = ""
    for i in range (0,len(word)):
        oldletter = word[i]
        pos = code.find(oldletter)
        if pos != -1:
            newpos = (pos-i-1)%26
            decryptedword += code[newpos]
    return decryptedword

#encodedt = "rpw qdwe rpw fdzrft iqh rpw haio zzzkloz dpny soj fte ntul rpwuo nxzsea rpwuo htlo rpwuo zzakla dtaei ytippo rqihqcphcjpq"
#encodedw = "qdwe"

#print (decodeword(encodedw,code))

encodedtext = ""
for word in text.split(" "):
    encodedtext += decodeword(word,code)
    encodedtext += " "

print (encodedtext)

decodedtext = ""
for word in encodedtext.split(" "):
    decodedtext += encodeword(word,code)
    decodedtext += " "

print (decodedtext)