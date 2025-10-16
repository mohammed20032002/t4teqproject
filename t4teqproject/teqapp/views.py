from datetime import datetime
from django.shortcuts import render, redirect
import pymongo
connection_string='mongodb+srv://mohammedabdullah:mohammedstar@cluster0.hngcxgf.mongodb.net/'
client = pymongo.MongoClient(connection_string)
db= client['ABDULLAH']
Enquiry = db['T4TEQ PROJECT']
Student = db['T4TEQ STUDENT']
authStu=''
# Borrow = db['T4TEQ BORROW']
def fun(request):
    return render(request, 'welcomepg.html')
def admin(request):
    return render(request, 'admin.html')
def adminauthorization(request):
    return render(request, 'adminpage.html')

def bookshow():
    dt = Enquiry.find()
    context = {'data': []}
    for x in dt:
        tem = [x['bid'], x['bname'], x['deptname'], x['aname'],x['count']]
        context['data'].append(tem)
    return context
def studshow():
    dt = Student.find()
    context = {'data': []}
    for x in dt:
        tem = [x['studid'], x['studname'], x['studdept'], x['studmob']]
        context['data'].append(tem)
    return context
def borrowshow(request):
    dt = Enquiry.find()
    context = {'data': []}
    for x in dt:
        tem = [x['studid'], x['studname'], x['bid'], x['bookname'], x['aname'], x['studdept']]
        context['data'].append(tem)
    return context

def adpage(request):
    if request.GET.get('bt') =='Book':
        return render(request, 'adminbook.html')
    elif request.GET.get('bt')=='Book Details':
        return render(request, 'adbookdetails.html',bookshow())
    elif request.GET.get('bt')=='Student':
        return render(request, 'adminstudinfo.html')
    elif request.GET.get('bt')=='Student Details':
        return render(request, 'adstuddetails.html',studshow())
    return render(request, 'adminpage.html')

def book(request):
    if request.GET.get('bt')=='Add':
        Enquiry.insert_one({
            "bid": request.GET.get('bid'),
            "bname": request.GET.get('bname'),
            "deptname": request.GET.get('deptname'),
            "aname": request.GET.get('aname'),
            "count": int(request.GET.get('count',0)),
        })
    elif request.GET.get('bt')=='Update':
        filter={"bid" : request.GET.get('bid')}
        newValues={"$set":{
            "bname": request.GET.get('bname'),
            "deptname": request.GET.get('deptname'),
            # "cname": request.GET.get('cname'),
            "aname": request.GET.get('aname'),
            "count": int(request.GET.get('count', 0)),
        }}
        Enquiry.update_one(filter,newValues)
    elif request.GET.get('bt')=='Delete':
        Enquiry.delete_one({ "bid":request.GET.get('bid') })
    elif request.GET.get('bt')=='View':
        return render(request, 'adbookdetails.html',bookshow())
    return render(request, 'adminbook.html')

def student(request):
    if request.GET.get('bt')=='ADD':
        Student.insert_one({
            "studid": request.GET.get('studid'),
            "studname": request.GET.get('studname'),
            "studdept": request.GET.get('studdept'),
            "studmob": request.GET.get('studmob'),
            "booksBor":[]
        })
    elif request.GET.get('bt')=='UPDATE':
        filter={"studid" : request.GET.get('studid')}
        newValues={"$set":{
            "studname": request.GET.get('studname'),
            "studept": request.GET.get('studdept'),
            "studmob": request.GET.get('studmob'),
        }}
        Student.update_one(filter,newValues)
    elif request.GET.get('bt')=='DELETE':
        Student.delete_one({
            "studid":request.GET.get('studid')
        })
    elif request.GET.get('bt')=='VIEW':
        return render(request, 'adstuddetails.html',studshow())
    elif request.GET.get('bt') == 'BORROWED BOOKS':
        return render(request, 'borrowlist.html', borrowshow(request))
    return render(request, 'adminstudinfo.html')
def stud(request):
    return render(request, 'stud.html')


def studauthorization(request):
    dt = Student.find()
    context = {'data': []}
    authStu=request.GET.get('studid')
    pwd=request.GET.get('studpwd')
    for x in dt:
        if x['studid']==authStu and x['studmob']==pwd:
            authStu = x['studid']
            print(authStu)
            return render(request, 'studsearch.html',{'sid':authStu})
    else:
        return render(request, 'stud.html',{"msg":"wrong user and password"})

context = {}
def studentborrow(request):
    authStu = request.GET.get('inp1')
    print(authStu,'****inside student***')
    dt = Enquiry.find()
    if request.GET.get('bt') == 'search':
        tbid=request.GET.get('bid22')
        for x in dt:
            if x['bid'] == tbid:
                context['bname']=x['bname']
                context['deptname'] = x['deptname']
                context['aname'] = x['aname']
                print(authStu)
                context['sid'] = authStu
                context['bid'] = tbid
                return render(request,'studsearch.html',context)
    elif   request.GET.get('bt')=='borrow':
        for x in dt:
            if x['bid']==context['bid']:
                if x['count']>0:
                    tcnt=x['count']-1
                    filter = {"bid": context['bid']}
                    newValues = {"$set": {
                                "count": tcnt,
                            }}
                # print("*******", context['bid'], "*******")

                # filter = {"studid": authStu}
                # newValues = {"$set": {
                #     "studname": request.GET.get('studname'),
                #     "studept": request.GET.get('studdept'),
                #     "studmob": request.GET.get('studmob'),
                # }}
                # Student.update_one(filter, newValues)
                print("\n\n****",authStu,"***\n\n")
                return render(request, 'studsearch.html', context)
    elif   request.GET.get('bt')=='return':
            for x in dt:
                if x['bid']==context['bid']:
                    if x['count']>0:
                        tcnt=x['count']+1
                        filter = {"bid": context['bid']}
                        newValues = {"$set": {
                                    "count": tcnt,
                                }}
                    print("*******", context['bid'], "*******")
                    Enquiry.update_one(filter, newValues)
                    return render(request, 'studsearch.html', {'sid':authStu})
    elif request.GET.get('bt')=='owned':
        dt = Student.find()
        #context = {'data': []}
        for x in dt:
            if authStu==x['studid']:
                tl=x['booksBor']
                for x in tl:
                    pass
        return render(request, 'borrowlist.html', borrowshow(request))

    elif request.GET.get('bt')=='logout':
        return render(request, 'welcomepg.html')
    return render(request, 'studsearch.html', {'sid':authStu})












# def studentborrow(request):
#
#     if request.GET.get('bt') == 'search':
#         bk_id = request.GET.get('bid').strip()
#         bk =Enquiry.find_one({'bid':bk_id})
#         if not bk:
#             return render(request, 'studsearch.html',{"msg":"Book not found"})
#         context = {
#             "bid": bk.get('bid'),
#             "bname": bk.get('bname'),
#             "aname": bk.get('aname'),
#             "deptname":bk.get('deptname'),
#             # "course": bk.get('course'),
#         }
#         return render(request, 'studsearch.html',context)
#
#     elif request.GET.get('bt') =='borrow':
#         stud_id = request.session.get('studid')
#         bk_id = request.GET.get('bid')
#         std = (Student.find_one ({ "studid":stud_id}))
#         # print("studentId from form:", std_id)
#         if not std:
#             return render(request, 'studsearch.html', {"msg":"Student not found"})
#         bk = Enquiry.find_one({ "bid": bk_id
#         })
#         if not bk:
#             return render(request, 'studsearch.html', {"msg":"Book not found"})
#         try:
#             available = int(bk.get("count",0))
#         except:
#             available = 0
#         if available <= 0:
#             return render(request, 'studsearch.html', {"msg":"Book not available"})
#         Enquiry.update_one({"bid":bk_id},{"$inc":{"count": -1}})
#
#         Student.update_one(
#             {"studid":stud_id},
#           {"$push": {
#               "studentborrow": {
#                   "bid": bk.get("bid"),
#                   "bname": bk.get("bname"),
#                   "aname": bk.get("aname"),
#                   "date": datetime.now().strftime('%Y-%m-%d'), }
#           }}
#         )
#         return render(request, 'studsearch.html', {"msg":"Book Borrowed Successfully"})
#
#
#
#     elif request.GET.get('bt') == 'return':
#         std_id = request.session.get('studid')
#         bk_id = request.GET.get('bid')
#         std = Student.find_one({"studid":std_id})
#
#         if not std:
#             return render(request, 'studsearch.html', {"msg":"No active borrow record found"})
#         Borrowbk = std.get("studentborrow", [])
#         found = any(b.get('bid') == bk_id for b in Borrowbk)
#
#         if not found:
#             return render(request, 'studsearch.html', {"msg":"Book not Borrowed by this student"})
#
#         Enquiry.update_one({"bid":bk_id},{"$inc":{"count": 1}})
#
#         Student.update_one(
#             {"studid":std_id},
#           {"$pull": {"studentborrow": {"bid": bk_id}}} )
#         return render(request, 'studsearch.html', {"msg":"Book Return Successfully"})
#
#     elif request.GET.get('bt') == "logout":
#         request.session.flush()
#         return render(request, 'welcomepg.html')
#
#     elif request.GET.get('bt')=='owned':
#         std_id = Student.find_one({
#             "studid":request.GET.get('studid')
#         })
#         if not std_id:
#             return render(request, 'studsearch.html', {"msg":"Student not found"})
#         Borrowbk = std_id.get("studentborrow", [])
#         context = {"data": Borrowbk}
#         return render(request, 'borrowlist.html', context)
#     return render(request,'studsearch.html')

# from django.shortcuts import render, redirect
# import pymongo
# connection_string='mongodb+srv://mohammedabdullah:mohammedstar@cluster0.hngcxgf.mongodb.net/'
# client = pymongo.MongoClient(connection_string)
# db= client['ABDULLAH']
# Enquiry = db['T4TEQ PROJECT']
# Student = db['T4TEQ STUDENT']
# Borrow = db['T4TEQ BORROW']
# def fun(request):
#   return render(request, 'welcomepg.html')
# def admin(request):
#   return render(request, 'admin.html')
# def adminauthorization(request): \
#    return render(request, 'adminpage.html')
# def bookshow():
# dt = Enquiry.find()
# context = {'data': []}
# for x in dt:
# tem = [x['bid'], x['bname'], x['deptname'], x['aname'],x['count']]
# context['data'].append(tem)
# return context
# def studshow():
# dt = Student.find()
# context = {'data': []}
# for x in dt:
# tem = [x['studid'], x['studname'], x['studdept'], x['studmob']]
# context['data'].append(tem)
# return context
# def borrowshow(request):
# dt = Enquiry.find()
# context = {'data': []}
# for x in dt:
# tem = [x['studid'], x['studname'], x['bid'], x['bookname'], x['aname'], x['studdept']]
# context['data'].append(tem)
# return context
# def adpage(request):
# if request.GET.get('bt') =='Book':
# return render(request, 'adminbook.html')
# elif request.GET.get('bt')=='Book Details':
# return render(request, 'adbookdetails.html',bookshow())
# elif request.GET.get('bt')=='Student':
# return render(request, 'adminstudinfo.html')
# elif request.GET.get('bt')=='Student Details':
# return render(request, 'adstuddetails.html',studshow())
# return render(request, 'adminpage.html')
# def book(request):
# if request.GET.get('bt')=='Add':
# Enquiry.insert_one({
# "bid": request.GET.get('bid'),
# "bname": request.GET.get('bname'),
# "deptname": request.GET.get('deptname'),
# "aname": request.GET.get('aname'),
# "count": int(request.GET.get('count',0)),
# })
# elif request.GET.get('bt')=='Update':
# filter={"bid" : request.GET.get('bid')}
# newValues={"$set":{
# "bname": request.GET.get('bname'),
# "deptname": request.GET.get('deptname'),
# #"cname": request.GET.get('cname'),
# "aname": request.GET.get('aname'),
# "count": int(request.GET.get('count', 0)),
# }}
# Enquiry.update_one(filter,newValues)
# elif request.GET.get('bt')=='Delete':
# Enquiry.delete_one({ "bid":request.GET.get('bid') })
# elif request.GET.get('bt')=='View':
# return render(request, 'adbookdetails.html',bookshow())
# return render(request, 'adminbook.html')
# def student(request):
# if request.GET.get('bt')=='ADD':
# Student.insert_one
# ({
# "studid": request.GET.get('studid'),
# "studname": request.GET.get('studname'),
# "studdept": request.GET.get('studdept'),
# "studmob": request.GET.get('studmob'),
# "booksBor":[] })
# elif request.GET.get('bt')=='UPDATE':
# filter={"studid" : request.GET.get('studid')}
# newValues={"$set":
# { "studname": request.GET.get('studname'),
# "studept": request.GET.get('studdept'),
# "studmob": request.GET.get('studmob'),
# }}
# Student.update_one(filter,newValues)
# elif request.GET.get('bt')=='DELETE':
# Student.delete_one({ "studid":request.GET.get('studid') })
# elif request.GET.get('bt')=='VIEW':
# return render(request, 'adstuddetails.html',studshow())
# elif request.GET.get('bt') == 'BORROWED BOOKS':
# return render(request, 'borrowlist.html', borrowshow(request))
# return render(request, 'adminstudinfo.html')
# def stud(request):
# return render(request, 'stud.html')
# authStu=''
# def studauthorization(request):
# dt = Student.find()
# context = {'data': []}
# #print("\n\n",dt,"\n\n")
# sid=request.GET.get('studid')
# pwd=request.GET.get('studpwd')
# for x in dt:
# #print("\n\n", x, "\n\n")
# if x['studid']==sid and x['studmob']==pwd:
# authStu = x['studid']
# return render(request, 'studsearch.html',{'sid':sid})
# else:
# return render(request, 'stud.html',{"msg":"wrong user and password"})
# context = {} def studentborrow(request): dt = Enquiry.find()
# if request.GET.get('bt') == 'search':
# tbid=request.GET.get('bid22') for x in dt: if x['bid'] == tbid:
# context['bname']=x['bname']
# context['deptname'] = x['deptname']
# context['aname'] = x['aname']
# context['sid'] = authStu
# context['bid'] = tbid
# return render(request,'studsearch.html',context)
# elif request.GET.get('bt')=='borrow':
# for x in dt: if x['bid']==context['bid']:
# if x['count']>0: tcnt=x['count']-1
# filter = {"bid": context['bid']}
# newValues = {"$set": { "count": tcnt, }}
# print("\n\n****",authStu,"***\n\n")
# return render(request, 'studsearch.html', context)
# elif request.GET.get('bt')=='return':
# for x in dt: if x['bid']==context['bid']:
# if x['count']>0: tcnt=x['count']+1
# filter = {"bid": context['bid']}
# newValues = {"$set": { "count": tcnt, }}
# print("*******", context['bid'], "*******")
# Enquiry.update_one(filter, newValues)
# return render(request, 'studsearch.html', context)
# elif request.GET.get('bt')=='owned':
# dt = Student.find() #context = {'data': []} for x in dt:
# if authStu==x['studid']: tl=x['booksBor']
# for x in tl:
# pass
# return render(request, 'borrowlist.html', borrowshow(request))
# elif request.GET.get('bt')=='logout':
# return render(request, 'welcomepg.html')
# return render(request, 'studsearch.html', context)
