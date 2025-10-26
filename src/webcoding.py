import os

import pyqrcode
import png

from flask import *
from werkzeug.utils import secure_filename

from dbconnection import *
app=Flask(__name__)
app.secret_key="456"
@app.route('/')
def log():
    return render_template('/loginindex.html')


@app.route('/login',methods=['get','post'])
def login():
    Username=request.form['textfield']
    Password=request.form['textfield2']
    qry= "select * from login where Username=%s and Password=%s"
    val = (Username,Password)
    res =selectone(qry,val)
    if res is None:
        return '''<script> alert('invalid');window.location="/"</script>'''
    elif res['type']=='admin':
        session['lid'] = res['Id']
        return redirect('/adminhome')
    elif res['type'] == 'sales':
        session['lid']=res['Id']
        # qry="SELECT id FROM login where Username=%s and Password=%s"
        # val=(Username,Password)
        # res=selectone(qry,val)
        # session['ids']=res
        return redirect('/saleshome')
    elif res['type'] == 'stock':
        session['lid'] = res['Id']
        return redirect('/Stock manager')
    else:
        return '''<script> alert('invalid');window.location="/"</script>'''


@app.route('/addproduct',methods=['get','post'])
def addproduct():
    return render_template('addproduct.html')

@app.route('/addproductpost',methods=['get','post'])
def addproductpost():
    pname = request.form['textfield']
    img = request.files['textfield2']
    pp=secure_filename(img.filename)
    img.save(os.path.join('static/product',pp))
    type = request.form['textfield4']
    details= request.form['textfield5']
    quantity = request.form['textfield6']
    price = request.form['textfield7']
    qry="INSERT INTO `product` VALUES(NULL,%s,%s,%s,%s,%s,%s)"
    val=(pname,type,details,pp,quantity,price)
    id=iud(qry,val)
    s=str(id)
    url = pyqrcode.create(s)
    url.png('static/qr/' + str(id) + '.png', scale=6)

    return '''<script> alert('added');window.location="/product#about"</script>'''


@app.route('/addsales',methods=['get','post'])
def addsales():
    return render_template('addsales.html')

@app.route('/addsalespost',methods=['get','post'])
def addsalespost():
    sname = request.form['textfield']
    sphone = request.form['textfield2']
    semail= request.form['textfield3']
    suser = request.form['textfield4']
    spass = request.form['textfield5']
    sales="sales"
    qry1="INSERT INTO `login` VALUE(NULL,%s,%s,'sales')"
    val1=(suser,spass)
    m=iud(qry1,val1)
    qry2="INSERT INTO`sales` VALUE(NULL,%s,%s,%s,%s)"
    val2=(m,sname,sphone,semail)
    iud(qry2, val2)
    return '''<script> alert('added');window.location="/managesales#about"</script>'''

@app.route('/Addstaff',methods=['get','post'])
def Addstaff():
    return render_template('Addstaff.html')

@app.route('/addstaffpost',methods=['get','post'])
def addstaffpost():
    fnames= request.form['textfield']
    lnames = request.form['textfield2']
    places= request.form['textfield3']
    posts = request.form['textfield4']
    pins = request.form['textfield5']
    phones = request.form['textfield6']
    emails= request.form['textfield7']
    users = request.form['textfield8']
    passs = request.form['textfield9']
    qry1 = "INSERT INTO `login` VALUE(NULL,%s,%s,'stock')"
    val1 = (users, passs)
    m = iud(qry1, val1)
    qry2="INSERT INTO`stock_manager`VALUES(NULL, % s, % s, % s, % s, % s, % s, % s, % s)"
    val2=(m,fnames,lnames,places,posts,pins,phones,emails)
    iud(qry2, val2)
    return '''<script> alert('added');window.location="/staff"</script>'''


@app.route('/Addstock',methods=['get','post'])
def Addstock():
    q="SELECT * FROM `product` "
    res=selectall(q)
    return render_template('Addstock.html',val=res)
@app.route('/Addstockpost',methods=['get','post'])
def addstockpost():
    pid= request.form['textfield']
    quantity = request.form['textfield2']

    q="SELECT * FROM `stock` WHERE `p_id`=%s"
    re=selectone(q,pid)
    if re is None:
        qry1="INSERT INTO `stock` VALUES(NULL,%s,%s)"
        val1=(pid,quantity)
        iud(qry1,val1)
        return '''<script> alert('done');window.location="/stockproduct#about"</script>'''
    else:
        qry="update `stock` set quantity=%s where p_id=%s"
        val=(quantity,pid)
        iud(qry, val)
        return '''<script> alert('Updated');window.location="/stockproduct#about"</script>'''


@app.route('/addtocart',methods=['get','post'])
def addtocart():
    return render_template('addtocart.html')

@app.route('/adminhome',methods=['get','post'])
def adminhome():
    return render_template('adminhome.html')


@app.route('/cashbook1',methods=['get'])
def cashbook1():
    return render_template('cashbook.html',status='ok')


@app.route('/cashbook',methods=['get','post'])
def cashbook():
    type=request.form['select']
    print(type)
    if type=='user':
        qry = "SELECT user.*,`user`.`Firstname`AS Name ,bill.* FROM `user` JOIN `bill` ON user.`L_id`=bill.`S_id`"
        res = selectall(qry)
        print(res)
        return render_template('cashbook.html', val=res)
    elif type=='sales':
        qry = "SELECT sales.*,bill.* FROM `sales` JOIN `bill` ON sales.`L_id`=bill.`S_id`"
        res = selectall(qry)
        print(res)
        return render_template('cashbook.html', val=res)
    elif type=='none':
        return render_template('cashbook.html',status='ok')

@app.route('/feedback',methods=['get','post'])
def feedback():
    qry = "SELECT user.Firstname,feedback.Feedback,feedback.Date FROM `user` JOIN `feedback`ON user.L_id=feedback.id"
    res=selectall(qry)
    return render_template('feedback.html',val=res)

@app.route('/generatebill1',methods=['get','post'])
def generatebill1():
    # qry="SELECT * FROM  product JOIN `bill_details`ON `bill_details`.`P_id`=`product`.`P_id` JOIN `bill`ON `bill`.B_id=`bill_details`.B_id"
    # res=selectall(qry)
    return render_template('generatebill1.html',val=[])


@app.route('/submitbill',methods=['get','post'])
def submitbill():
    qry="UPDATE `bill` SET `Status`='completed',`G_amount`=%s WHERE `B_id`=%s"
    val=(session['tp'],session['bid'])
    iud(qry,val)
    return '''<script>alert('Completed');window.location="/generatebill1#about"</script>'''


@app.route('/generatebill11',methods=['get','post'])
def generatebill11():
    qry="SELECT *,`Qty`*`Price` AS tp FROM  product JOIN `bill_details`ON `bill_details`.`P_id`=`product`.`P_id` WHERE `B_id`=%s"
    res=selectall2(qry,session['bid'])
    qry="SELECT SUM(`Qty`*`Price`) AS tp FROM  product JOIN `bill_details`ON `bill_details`.`P_id`=`product`.`P_id` WHERE `B_id`=%s"
    tp=selectone(qry,session['bid'])['tp']
    session['tp']=tp
    return render_template('generatebill1.html',val=res,tp=tp)

@app.route('/generatebill2',methods=['get','post'])
def generatebill2():
    qry="SELECT Name,Image,P_id FROM product "
    res=selectall(qry)
    return render_template('generatebill2.html',val=res)

@app.route('/generatebill3',methods=['get','post'])
def generatebill3():
    id = request.args.get('id')
    session['idb']=id
    qry="SELECT Name,Image,Quantity,Price FROM product  WHERE P_id=%s"
    res=selectone(qry,id)
    return render_template('generatebill3.html',val=res)

@app.route('/addbill',methods=['get','post'])
def addbill():

    qty = request.form['textfield3']
    qry="SELECT `B_id` FROM `bill` WHERE `S_id`=%s AND `Status`='pending'"
    res=selectone(qry,session['lid'])
    bid=0
    if res is None:
        qry="insert into bill values(null,%s,curdate(),0,'pending')"
        val=(session['lid'])
        bid=iud(qry,val)
    else:
        bid=res['B_id']
    session['bid']=bid

    qry = "insert into bill_details values(null,%s,%s,%s)"
    val = (bid,session['idb'],qty)
    iud(qry, val)
    return '''<script>alert('added');window.location="/generatebill11#about"</script>'''


@app.route('/managesales',methods=['get','post'])
def managesales():
    qry = "SELECT * FROM `sales`"
    res = selectall(qry)
    return render_template('managesales.html',val=res)

@app.route('/deletesales',methods=['get','post'])
def delsales():
    id=request.args.get('id')
    qry="DELETE FROM`sales` WHERE L_id=%s"
    val=(id)
    iud(qry,val)
    return '''<script> alert('Deleted');window.location="/managesales#about"</script>'''


@app.route('/edits',methods=['get','post'])
def edtits():
    lid = request.args.get('id')
    print(lid)
    session['sid']=lid
    qry="select * from sales where `L_id`=%s "
    val=lid
    res=selectone(qry,val)
    return render_template('editsales.html',val=res)


@app.route('/salesedit',methods=['get','post'])
def edtsales():
    sname = request.form['textfield']
    sphone = request.form['textfield2']
    semail = request.form['textfield3']
    qry="update sales set Name=%s,Phone=%s,Email=%s where L_id=%s "
    val=(sname,sphone,semail,session['sid'])
    iud(qry,val)
    return '''<script>alert('updated');window.location="/managesales#about"</script>'''


@app.route('/product',methods=['get','post'])
def product():
    qry = "SELECT * FROM `product`"
    res = selectall(qry)
    return render_template('product.html',val=res)
@app.route('/deleteproduct',methods=['get','post'])
def delproduct():
    pid=request.args.get('pid')
    qry="DELETE FROM`product` WHERE P_id=%s"
    val=(pid)
    iud(qry,val)
    return '''<script> alert('Deleted');window.location="/product#about"</script>'''

@app.route('/edit',methods=['get','post'])
def edt():
    pid = request.args.get('pid')
    session['pid']=pid
    qry="select * from product where P_id=%s"
    res=selectone(qry,pid)
    return render_template('edit.html',val=res)


@app.route('/editproduct',methods=['get','post'])
def edtproduct():
    try:
        pname = request.form['textfield']
        img = request.files['textfield2']
        pp = secure_filename(img.filename)
        img.save(os.path.join('static/product', pp))
        type = request.form['textfield4']
        details = request.form['textfield5']
        quantity = request.form['textfield6']
        price = request.form['textfield7']
        qry="update product set Name=%s,Type=%s,Description=%s,Image=%s,Quantity=%s,Price=%s where P_id=%s "
        val=(pname,type,details,pp,quantity,price,session['pid'])
        iud(qry,val)
        return '''<script>alert('updated');window.location="/product#about"</script>'''
    except Exception as e:
        pname = request.form['textfield']
        type = request.form['textfield4']
        details = request.form['textfield5']
        quantity = request.form['textfield6']
        price = request.form['textfield7']
        qry = "update product set Name=%s,Type=%s,Description=%s,Quantity=%s,Price=%s where P_id=%s "
        val = (pname, type, details, quantity, price, session['pid'])
        iud(qry, val)
        return '''<script>alert('updated');window.location="/product#about"</script>'''


@app.route('/saleshome',methods=['get','post'])
def saleshome():
    return render_template('saleshome.html')

@app.route('/sendcomplain',methods=['get','post'])
def sendcomplain():
    return render_template('sendcomplain.html')

@app.route('/sendfeedback',methods=['get','post'])
def sendfeedback():
    return render_template('sendfeedback.html')

@app.route('/updatefeedback',methods=['get','post'])
def feedbackupdate():
    feedback=request.form['textfield']
    qry="INSERT INTO feedback VALUES (NULL,%s,%s,CURDATE())"
    val = ( session['lid'],feedback)
    iud(qry, val)
    return '''<script> alert('Send Successfully');window.location="saleshome#about"</script>'''

@app.route('/sendquantity',methods=['get','post'])
def sendquantity():
    return render_template('sendquantity.html')

@app.route('/Sendreply',methods=['get','post'])
def Sendreply():
    id=request.args.get('id')
    session['cid']=id
    return render_template('Sendreply.html')

@app.route('/replyupdate',methods=['get','post'])
def replyupdate():
    reply=request.form['textfield']
    qry="UPDATE complaint set Reply=%s WHERE id=%s"
    val=(reply,session['cid'])
    iud(qry,val)
    return '''<script> alert('Replayed');window.location="/viewcomplaint#about"</script>'''

@app.route('/staff',methods=['get','post'])
def staff():
    qry = "SELECT * FROM `stock_manager`"
    res = selectall(qry)
    return render_template('staff.html',val=res)

@app.route('/deletestaff',methods=['get','post'])
def delstaff():
    tid=request.args.get('tid')
    qry="DELETE FROM `stock_manager`WHERE L_id=%s"
    val=(tid)
    iud(qry,val)
    return '''<script> alert('Deleted');window.location="/staff#about"</script>'''

@app.route('/editstaff',methods=['get','post'])
def edtstff():
    tid = request.args.get('tid')
    session['tid']=tid
    qry="SELECT * FROM `stock_manager`WHERE L_id=%s"
    res=selectone(qry,tid)
    return render_template('editstaff.html',val=res)


@app.route('/edistaff',methods=['get','post'])
def edtstaf():
    tfname = request.form['textfield']
    tlname = request.form['textfield2']
    tplace = request.form['textfield3']
    tpost = request.form['textfield4']
    tpin= request.form['textfield5']
    tphone = request.form['textfield6']
    temail = request.form['textfield7']
    qry="UPDATE `stock_manager` SET F_name=%s,L_name=%s,Place=%s,Post=%s,Pin=%s,Phone=%s,Email=%s WHERE L_id=%s "
    val=(tfname,tlname,tplace,tpost,tpin,tphone,temail,session['tid'])
    iud(qry,val)
    return '''<script>alert('updated');window.location="/staff#about"</script>'''


@app.route('/Stock manager',methods=['get','post'])
def Stock_manager():
    return render_template('Stock manager.html')

@app.route('/stock',methods=['get','post'])
def stock():
    qry = "SELECT product.Name,product.Image,stock.quantity FROM `product` JOIN `stock` ON product.P_id=stock.p_id"
    res = selectall(qry)
    # return render_template('stock.html',val=res)
    return render_template('stock.html',val=res)

@app.route('/salesstock',methods=['get','post'])
def salesstock():
    qry = "SELECT product.Name,product.Image,stock.quantity FROM `product` JOIN `stock` ON product.P_id=stock.p_id"
    res = selectall(qry)
    # return render_template('stock.html',val=res)
    return render_template('salesstock.html',val=res)

@app.route('/stockproduct',methods=['get','post'])
def stockproduct():
    qry = "SELECT product.Name,product.P_id,product.Image,stock.quantity FROM `product` JOIN `stock` ON product.P_id=stock.p_id"
    res = selectall(qry)
    return render_template('stockproduct.html',val=res)

@app.route('/stockreport',methods=['get','post'])
def stockreport():
    return render_template('stockreport.html')


@app.route('/userhome',methods=['get','post'])
def userhome():
    return render_template('userhome.html')

@app.route('/View&sendreply',methods=['get','post'])
def Viewandsendreply():
    return render_template('View&sendreply.html')

@app.route('/view_stock',methods=['get','post'])
def view_stock():
    return render_template('view_stock.html')

@app.route('/viewbill',methods=['get','post'])
def viewbill():
    qry="   SELECT user.Firstname,`user`.`lastname`,bill.* FROM `user` JOIN`bill` ON user.`L_id`=bill.`S_id`"
    res = selectall(qry)
    return render_template('viewbill.html',val=res)

@app.route('/viewcomplaint',methods=['get','post'])
def viewcomplaint():
    qry = "SELECT user.Firstname,complaint.Complaint,complaint.Date,complaint.id,complaint.Reply FROM `user` JOIN `complaint`ON user.L_id=complaint.id "
    res = selectall(qry)
    return render_template('viewcomplaint.html',val=res)




app.run(debug=True)