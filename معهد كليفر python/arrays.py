a=[10,50,60,10,80]#قابله للتغير غير ثابته
b=(20,80,10,50)#غير قابله للتغي وثابته 
c={10,50,100,10}#غير قابله للتغير وغير  ثابته
z={100,50,60}

print("list=",a)
print("Tuple=",b)
print("set=",c)

# print(a[2])

# print(len(a))
# print(len(b))
# print(len(c))
# print(max(c))
# print(min(a))
# print(sum(c))
# #####--------------------list#
# a.append(400)#jتضيف قيمه دخل المصفوفه
# print(a)

# a.append("ahmed")
# print(a)

# a.insert(1,40)# تضيف قيمه للوقع المحدد
# print(a)

# a[2]=90#استبدال القيمه
# print(a)

# a.remove(10)
# print(a)

# a.pop()#بشكل افتراضي ان لم تحدد القيمهتحذف اخر شي 
# print(a)

# a.pop(2)#اذا حددت موقع تحذفه
# print(a)

# a.sort()#ترتيب تصاعدي
# print(a)

# a.reverse()#ترتيب تنازلي 
# print(a)
# #----------------------------Tuple#---------------------------------

# print(b.count(10))#ترجع عدد مرات تكرارالقيمه

# print(b.index(10))#ترجع موقع اول ظهور للقيمه


#----------------------------------------set---------------------------------------

c.add(100)#اضافه قميه في البدايه
print(c)

c.remove(10)##تحذف القيمه المحدده
print(c)

c.discard(10)#تحذف القيمه المحدده
print(c)

print(c.union(z))#توجد نقاط الاتحاد

print(c.intersection(z))#توجد نقاط التقاطع

print(c.difference)#توجد الاختلاف

print(z.difference(c))

c.clear()
print(c)


#------------------------------------dic function-------------------------------#

dic1={ 'id': 1,'name' :'ahmed'  , 'mobile' : '776396303'          }

dic={
    1:"ahmed"
    2:"almshali"
    3:"salem"
}

print(dic['name'])
print(dic1[2])
print(len(dic1))
print(dic.items())
print(dic.keys())
print(dic.values())

dic.update("name":"ahmed":,'age':22)