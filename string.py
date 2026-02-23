#indexing الوصول الى الحرف يبدا العد من0 اسمه 
word="python"
print(word[0])
print(word[2])
print(word[5])

#slicingتقطيع النصوص اسمه 
word="python"
print(word[0:3])
print(word[4:5])
#اهم دالتين لتنضيف البيانات
text="  ahmed almshali  "
print(text.upper())#تحويل كل الحروف للكبير
print(text.lower())#تحويل كل الحروف لصغير
print(text.strip())#تحذف المسافات الذايده من البدايه والنهايه

#دالة الطول len
name="ahmed"
print(len(name))

fullName="ahmed","almshali"
print(fullName)
fname="ahmed"
lname="almshali"
fname="ahmed"
fullName= fname+"" + lname
print(fullName)
str1=" "
str2="-"
print(str1.join(fname))
print(str2.join(fname))