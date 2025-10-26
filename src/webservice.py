from flask import *
from src.dbconnection import *
app=Flask(__name__)

@app.route('/login',methods=['post'])
def login():
     username=request.form['un']
     print(username)
     password=request.form['pwd']
     print(password)
     print(username,password)
     qry="SELECT * FROM `login` WHERE `Username`=%s AND `Password`=%s AND `type`='user'"
     val=(username,password)
     res=selectone(qry,val)

     if res is None:
         return jsonify({'task':"invalid"})
     else:
         return jsonify({'task':"valid","id":res['Id']})

@app.route('/reg',methods=['post'])
def reg():
    fname = request.form['fn']
    lname = request.form['ln']
    phone = request.form['phn']
    email = request.form['mail']
    place = request.form['plc']
    post = request.form['po']
    pin = request.form['pin']
    un = request.form['un']
    pwd = request.form['pwd']
    qry = "INSERT INTO `login` VALUES(NULL,%s,%s,'user')"
    val =(un,pwd)
    lid = iud(qry,val)
    qry2="INSERT INTO `user` VALUES(NULL,%s,%s,%s,%s,%s,%s,%s,%s)"
    val2=(str(lid),fname,lname,phone,email,place,post,pin)
    iud(qry2,val2)

    return jsonify({'task': "success"})

@app.route('/addproduct', methods=['post'])
def addproduct():
         pid = request.form['pid']
         uid= request.form['uid']
         quantity = request.form['qty']
         q="SELECT * FROM `bill` WHERE `Status`='pending' AND `S_id`=%s"
         res=selectone(q,uid)
         if res is None:

             qr="INSERT INTO `bill` VALUES(NULL,%s,CURDATE(),'0','pending')"
             id=iud(qr,uid)
             qry = "INSERT INTO `bill_details` VALUES(null,%s,%s,%s)"
             val = (pid, id,quantity)
             iud(qry, val)
             return jsonify({'task': "success"})
         else:
             qry = "INSERT INTO `bill_details` VALUES(null,%s,%s,%s)"
             val = (pid,res['B_id'] , quantity)
             iud(qry, val)
             return jsonify({'task': "success"})









@app.route('/fbk', methods=['post'])
def fbk():
    lid = request.form['lid']
    fbk = request.form['fdbk']
    qry=("INSERT INTO `feedback` VALUES(NULL,%s,%s,CURDATE())")
    val = (lid, fbk)
    iud(qry, val)
    return jsonify({'task': "success"})

@app.route('/complaint', methods=['post'])
def complaint():
    lid = request.form['lid']
    complaint = request.form['cmplt']
    qry="INSERT INTO`complaint` VALUES(NULL,%s,%s,CURDATE(),'pending')"
    val =(lid, complaint)
    iud(qry,val)
    return jsonify({'task': "success"})

@app.route('/viewcomplaint', methods=['post'])
def viewcomplaint():
    lid=request.form['lid']
    qry = "SELECT * FROM `complaint` where id=%s"
    res=selectall2(qry,lid)
    return jsonify(res)

# @app.route('/viewbill',methods=['post'])
# def viewbill():
#     bid=request.form['bid']
#     date = request.form['date']
#     pid = request.form['pid']
#     qty = request.form['qty']
#     amount = request.form['amount']
#     status = request.form['status']
#     qry=("SELECT * FROM `bill_details`JOIN `bill` ON bil_details.B_id=bill.B_id")
#     val=(bid,date,pid,qty,amount,status)
#     res=selectall(qry,val)
#     if res is None:
#         qry="insert into bill values(null,%s,curdate(),0,'pending')"
#         val=(session['lid'])
#         bid=iud(qry,val)
#     else:
#         bid=res['B_id']
#     session['bid']=bid
#
#     qry = "insert into bill_details values(null,%s,%s,%s)"
#     val = (bid,session['idb'],qty)
#     iud(qry, val)
#     return jsonify(res)


@app.route('/generatebill', methods=['post'])
def generatebill():
    lid = request.form['lid']
    qry = "SELECT `bill`.*,`bill_details`.*,`product`.* FROM `bill` JOIN `bill_details` ON `bill`.`B_id`=`bill_details`.`B_id` JOIN `product` ON `product`.`P_id`=`bill_details`.`P_id` WHERE `bill`.`S_id`=%s AND `bill`.`Status`='pending'"
    res = selectall2(qry, lid)
    return jsonify(res)

@app.route('/delete', methods=['post'])
def delete():
    id=request.form['itemid']
    qry="DELETE FROM `bill_details` WHERE `Id`=%s"
    iud(qry,id)
    return jsonify({'task': "success"})


@app.route('/finish', methods=['post'])
def finish():
    bid=request.form['bid']
    amount=request.form['amount']
    qry="UPDATE `bill` SET `Status`='completed' AND  `G_amount`=%s WHERE `B_id`=%s"
    val=(amount,bid)
    iud(qry,val)
    return jsonify({'task': "success"})


#=============================BIOLL GENERATE============

@app.route('/userGenerateBillamt', methods=['post'])
def userGenerateBillamt():
    uid = request.form['uid']
    qry = "SELECT * FROM `bill` WHERE `S_id`=%s AND `Status`='finished'"
    val = uid
    res = selectall2(qry, val)
    ress=selectall2(qry,val)
    print("qwertyuiop",ress)
    tot=0
    for i in ress:
        tot=int(tot)+int(i['G_amount'])
    print("=========",tot)
    return jsonify({'task':tot})

@app.route('/userGenerateBill', methods=['post'])
def userGenerateBill():
    print(request.form,"12345678")

    uid = request.form['uid']
    qry = "SELECT * FROM `bill` WHERE`S_id`=%s and status='finished'"
    val = uid
    res = selectall2(qry, val)
    ress=selectall2(qry,val)
    tot=0
    for i in ress:
        tot=int(tot)+int(i['G_amount'])
    print("======++++++++",tot)
    return jsonify(res)

@app.route('/userAddToCart1', methods=['post'])
def userAddToCart1():
    print(request.form)
    uid = request.form['lid']
    print(uid)
    qry = "SELECT `product`.`Name`,`product`.`Price`,`bill_details`.`Qty`,`bill`.`G_amount`,`bill_details`.`Id` FROM`product` JOIN`bill_details`ON`bill_details`.`P_id`=`product`.`P_id` JOIN`bill`ON`bill`.`B_id`=`bill_details`.`B_id` WHERE `bill`.`S_id`=%s AND  bill.Status='pending'"
    # qry = "SELECT `product`.`Name`,`product`.`Price`,`bill_details`.`Qty`,`bill`.`G_amount`,`bill_details`.`Id` FROM`product` JOIN`bill_details`ON`bill_details`.`P_id`=`product`.`P_id` JOIN`bill`ON`bill`.`B_id`=`bill_details`.`B_id` WHERE `bill`.`S_id`=%s AND ( bill.Status='pending' OR bill.Status='finished')"
    val = uid
    res = selectall2(qry, val)
    print(res)
    return jsonify(res)

@app.route('/select_product', methods=['post'])
def select_product():
    pid = request.form['pid']
    qry = "SELECT * FROM `product` WHERE `P_id`=%s"
    val = pid
    res = selectall2(qry, val)
    print("qwereq",res)
    return jsonify(res)

@app.route('/viewproduct', methods=['post'])
def viewproduct():
    pid=request.form['pid']
    qry="SELECT * FROM `product` WHERE P_id='%s'"
    val= (pid)
    selectone(qry,val)
    return jsonify({'task': "success"})

@app.route('/generate_bill2', methods=['post'])
def generate_bill2():
    uid = request.form['lid']
    qry = "SELECT `product`.`Name`,`bill_details`.`B_id`,`bill_details`.`Qty`,`product`.`Price` FROM `bill_details` JOIN `product` ON`product`.`P_id`=`bill_details`.`P_id` JOIN `bill` ON`bill`.`B_id`=`bill_details`.`B_id` WHERE `bill`.`S_id`=%s and `bill`.`Status`='pending'"
    val = uid
    res = selectall2(qry, val)
    return jsonify(res)


@app.route('/generateBill3', methods=['post'])
def generateBill3():
    print("===================", request.form)
    qty = request.form['qty']
    lid = request.form['lid']
    pid = request.form['pid']
    p = request.form['price']
    tp = int(p) * int(qty)
    qry1 = "SELECT * FROM `bill` WHERE `S_id`=%s AND `Status`='pending'"
    res = selectone(qry1, lid)
    print(res)
    bid = 0
    if res is None:
        qry2 = "INSERT INTO `bill` VALUES(NULL,%s,CURDATE(),0,'pending')"
        val2 = lid
        bid = iud(qry2, val2)
    else:
        bid = res['B_id']
        print("bid==========", bid)
    qry3 = "SELECT `bill_details`.Id FROM `bill_details` JOIN `bill` ON `bill`.`B_id`= `bill_details`.`B_id` WHERE `bill`.`S_id`=%s AND `bill_details`.`P_id`=%s AND Status='pending'"
    val3 = (lid, pid)
    res3 = selectone(qry3, val3)
    print(res3, "================================")
    if res3 is None:
        # bdid = res3[5]
        qry2 = "INSERT INTO `bill_details` VALUES(NULL,%s,%s,%s)"
        val2 = (bid, pid, qty)
        iud(qry2, val2)
    else:
        bdid = res3['Id']
        qry4 = "UPDATE `bill_details` SET qty=qty+%s WHERE `Id`=%s"
        val4 = (qty, bdid)
        iud(qry4, val4)
    qry = "UPDATE `bill` SET `G_amount`=`G_amount`+%s WHERE `B_id`=%s"
    val = (tp, bid)
    iud(qry, val)
    return jsonify({'status': 'success'})

@app.route('/remove_item', methods=['post'])
def remove_item():
    print(request.form,"qwertyuio")
    bid = request.form['bid']
    qry1 = "DELETE FROM `bill` WHERE `B_id`=%s"
    qry2 = "DELETE FROM `bill_details` WHERE `B_id`=%s"
    iud(qry1, bid)
    iud(qry2, bid)
    return jsonify({'status': 'success'})


@app.route('/finishBill', methods=['post'])
def finishBill():
    lid = request.form['lid']
    qry = "SELECT * FROM `bill` WHERE `S_id`=%s AND `Status`='pending'"
    res = selectone(qry, lid)
    bid = 0
    print(res)
    if res is None:
        return jsonify({'status': 'fail'})
    else:
        bid = res['B_id']
        qry = "UPDATE `bill` SET Status='finished' WHERE `B_id`=%s"
        iud(qry, bid)

        return jsonify({'status': 'success'})

@app.route('/paymentDetails', methods=['post'])
def paymentDetails():
    uid = request.form['uid']
    qry = "SELECT * FROM `bank` WHERE uid=%s"
    res = selectall2(qry, uid)
    print(res)
    if res is not None:
        return jsonify(res)
    # else:
    #     return jsonify({"task":"no account for user"})


@app.route('/payment', methods=['post'])
def payment():
    print(request.form)
    bank = request.form['bank']
    bid = request.form['bid']
    account = request.form['account']
    ifsc = request.form['ifsc']
    pcode = request.form['payment_code']
    amount = request.form['amount']
    uid = request.form['uid']
    qry = "select * from `bank` where `Bank`=%s and `Accout_no`=%s and `IFSC`=%s and `Pay_code`=%s and `uid`=%s"
    val = (bank, account, ifsc, pcode, uid)
    res = selectone(qry, val)
    b = res['Amount']
    if res is None:
        return jsonify({'status': 'invalid account'})
    else:
        if float(b) < float(amount):
            return jsonify({'status': 'Insufficient Balance'})
        else:
            qry1 = "UPDATE `bank` SET `Amount`=`Amount`-%s WHERE `uid`=%s AND `Pay_code`=%s"
            val1 = (amount, uid, pcode)
            iud(qry1, val1)
            qq="SELECT * FROM `bill` WHERE `Status`='finished' AND S_id=%s"
            res=selectall2(qq,uid)
            for i in res:
                q = "UPDATE `bill` SET `Status`='paid' WHERE `B_id`=%s "
                iud(q, i['B_id'])

            return jsonify({'status': 'success'})


app.run(host='0.0.0.0',port=5000)