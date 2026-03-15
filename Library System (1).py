#TEAM CODEBLOODED

import wx
import csv
import random
from datetime import date,datetime,timedelta

app = wx.App()
frame = wx.Frame(None,title="LIBRARY MANAGEMENT SYSTEM", size=(700, 500))
panel = wx.Panel(frame, style=wx.SIMPLE_BORDER);panel.SetBackgroundColour("light blue")
txt=wx.StaticText(panel, label="LIBRARY MANAGEMENT SYSTEM");font = txt.GetFont();font.PointSize += 10;font = font.Bold();txt.SetFont(font)
sizer = wx.BoxSizer(wx.VERTICAL);sizer.Add(txt, 0, wx.ALL | wx.CENTER, 25)

#ADMIN FUNCTIONS

def admin(event):
    
    def admin_menu(event):
        
        #PASSWORD GENERATOR

        def pswd():
            
            chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
            existing = []
            
            with open("users.csv", "r") as f:
                for i in f:
                 line = i.strip().split(",")
                 pwd_column = line[-1]
                 existing.append(pwd_column)
                 
            while True:
                pwd = ""
                for i in range(6):
                    random_char = random.choice(chars)
                    pwd += random_char
                if pwd not in existing:
                    return pwd

        #ADMIN-VIEW RECORD

        def ad_view_rec(event):
            
                btn9.Destroy();btn10.Destroy();btn11.Destroy();btn12.Destroy()
                
                rows = []
                
                with open("users.csv", "r") as f:
                    reader = csv.reader(f)
                    header = next(reader)
                    for row in reader:
                        rows.append(row)
                    
                txt1=wx.StaticText(panel, label="USER RECORDS",pos=(670,140))
                font = txt1.GetFont();font.PointSize += 5;font = font.Bold();txt1.SetFont(font)
                
                list_ctrl = wx.ListCtrl(panel, style=wx.LC_REPORT | wx.BORDER_SIMPLE | wx.LC_HRULES | wx.LC_VRULES, pos=(20, 200), size=(1500, 500))
                
                for idx, col_name in enumerate(header):
                    list_ctrl.InsertColumn(idx, col_name, width=150)
                    
                for r_idx, row in enumerate(rows):
                    list_ctrl.InsertItem(r_idx, row[0])  
                    for c_idx, col in enumerate(row[1:]):
                        list_ctrl.SetItem(r_idx, c_idx + 1, col)

        #ADMIN-CREATE RECORD
                        
        def ad_create_rec(event):
            
            btn9.Destroy();btn10.Destroy();btn11.Destroy();btn12.Destroy()

            def can_borrow(event,SRN):
                
                last_rec = None
                with open("users.csv", "r") as f:
                    reader = csv.reader(f)
                    header = next(reader)
                    
                    for row in reader:
                        if row[0] == SRN:
                            last_rec = row
                
                status = last_rec[6].strip().lower() if last_rec[6] else ""
                fine_status = last_rec[8].strip().lower() if last_rec[8] else ""

                if status == "returned" or status == "returned late":
                    return True
                    
                elif status == "lost":
                    
                        if fine_status == "paid":
                            return True
                        
                        else:
                            dlg=wx.MessageDialog(frame, "CANNOT BORROW. FINE IS NOT PAID.", "Error", wx.OK | wx.ICON_ERROR)
                            dlg.ShowModal()
                            return False
                        
                else:
                    dlg=wx.MessageDialog(frame, "CANNOT BORROW. USER HAS AN ACTIVE BOOK.", "Error", wx.OK | wx.ICON_ERROR)
                    dlg.ShowModal()
                    return False

            #NEW USER
                
            def newu(event):
                
                def user_rec(SRN, password):
                    
                    txt5.Destroy();srn1.Destroy();btn_check.Destroy()
                    
                    txtb=wx.StaticText(panel, label="Enter name of the book:",pos=(600,200))
                    font = txtb.GetFont();font.PointSize += 3;font = font.Bold();txtb.SetFont(font)
                    
                    txti=wx.StaticText(panel, label="Issue date: ",pos=(600,275))
                    font = txti.GetFont();font.PointSize += 3;font = font.Bold();txti.SetFont(font)
                    
                    bk=wx.TextCtrl(panel, value="", pos=(600, 225), size=(200, 25))
                    issued=wx.TextCtrl(panel, value="", pos=(600, 300), size=(200, 25))
                    
                    def chk1(event):
                        
                        book = bk.GetValue()
                        issue=issued.GetValue()
                        
                        book_data = None
                        books = []

                        with open("books.csv", "r") as f:
                            reader = csv.reader(f)
                            header = next(reader)

                            for row in reader:
                                books.append(row)
                                if row[0].replace('"', '').strip().lower() == book.replace('"', '').strip().lower():
                                        book_data = row
                                    
                        if book_data is None:
                            dlg = wx.MessageDialog(frame,"BOOK NOT FOUND", "Error", wx.OK | wx.ICON_ERROR)
                            dlg.ShowModal()
                            return
                                    
                        available = int(book_data[4])
                        
                        if available == 0:
                            dlg = wx.MessageDialog(frame,"BOOK IS CURRENTLY NOT AVAILABLE FOR BORROW", "Error", wx.OK | wx.ICON_ERROR)
                            dlg.ShowModal()
                            return

                        for r in books:
                            if r[0].replace('"', '').strip().lower() == book.replace('"', '').strip().lower():
                                r[4] = str(int(r[4]) - 1)

                        with open("books.csv", "w", newline="") as f:
                            writer=csv.writer(f)
                            writer.writerow(header)
                            writer.writerows(books)

                        x = issue.split("-")
                        d = int(x[0])
                        m = int(x[1])
                        y = int(x[2])

                        issue_split = date(y, m, d)

                        due1 = issue_split + timedelta(days=15)
                        due = due1.strftime("%d-%m-%Y")

                        ret = ""
                        status = "Issued"
                        fine = ""
                        fine_status = ""

                        dlg1=wx.MessageDialog(frame,"Are you sure you want to create this record?", "Confirmation", wx.YES_NO | wx.ICON_INFORMATION)
                        res=dlg1.ShowModal()
                        
                        if res == wx.ID_YES:
                            rec = [SRN,book_data[0],book_data[1],issue,due,ret,status,fine,fine_status,password]
                            
                        else:
                            dlg=wx.MessageDialog(frame,"ACTION CANCELLED", "Error", wx.OK | wx.ICON_ERROR)
                            dlg.ShowModal()
                            return

                        with open("users.csv", "a", newline="") as f:
                            writer = csv.writer(f)
                            writer.writerow(rec)
                        
                        dlg2=wx.MessageDialog(frame,"RECORD CREATED SUCCESSFULLY", "Info", wx.OK | wx.ICON_INFORMATION)
                        dlg2.ShowModal()
                        
                    btn_check1 = wx.Button(panel, label="Create Record", pos=(680,350))
                    btn_check1.Bind(wx.EVT_BUTTON, chk1)

                btn13.Destroy();btn14.Destroy()
                
                txt5=wx.StaticText(panel, label="SRN:",pos=(600,150))
                font = txt5.GetFont();font.PointSize += 3;font = font.Bold();txt5.SetFont(font)
                
                srn1=wx.TextCtrl(panel, value="", pos=(600, 175), size=(200, 25))
                
                SRNs = []
                
                with open("users.csv", "r") as f:
                    for i in f:
                        line = i.strip().split(",")
                        SRNs.append(line[0])
                
                def chk(event):
                    
                    SRN = srn1.GetValue()
                    
                    if SRN in SRNs:
                        dlg=wx.MessageDialog(frame,"User already exists", "Error", wx.OK | wx.ICON_ERROR)
                        dlg.ShowModal()
                        return
                    
                    elif SRN not in SRNs :
                        password = pswd()
                        wx.MessageBox(f"Your password is: {password}. Please save your password for future access.", "IMPORTANT", wx.OK | wx.ICON_INFORMATION)
                        user_rec(SRN, password)
                        
                btn_check = wx.Button(panel, label="Create User", pos=(690,220))
                btn_check.Bind(wx.EVT_BUTTON, chk)

            #EXISTING USER
                
            def exiu(event):
                
                def user_rec(SRN, password):
                    
                    txt5.Destroy();srn1.Destroy();btn_check.Destroy()
                    
                    txtb=wx.StaticText(panel, label="Enter name of the book:",pos=(600,200))
                    font = txtb.GetFont();font.PointSize += 3; font = font.Bold();txtb.SetFont(font)
                    
                    txti=wx.StaticText(panel, label="Issue date: ",pos=(600,275))
                    font = txti.GetFont();font.PointSize += 3;font = font.Bold();txti.SetFont(font)

                    bk=wx.TextCtrl(panel, value="", pos=(600, 225), size=(200, 25))
                    issued=wx.TextCtrl(panel, value="", pos=(600, 300), size=(200, 25))
                    
                    def chk(event):
                        
                        book = bk.GetValue()
                        issue=issued.GetValue()
                        
                        book_data = None
                        books = []

                        with open("books.csv", "r") as f:
                            reader = csv.reader(f)
                            header = next(reader)

                            for row in reader:
                                books.append(row)
                                if row[0].replace('"', '').strip().lower() == book.replace('"', '').strip().lower():
                                        book_data = row
                                    
                        if book_data is None:
                            dlg=wx.MessageDialog(frame,"BOOK NOT FOUND", "Error", wx.OK | wx.ICON_ERROR)
                            dlg.ShowModal()
                            return
                                    
                        available = int(book_data[4])
                        if available == 0:
                            dlg=wx.MessageDialog(frame,"BOOK IS CURRENTLY NOT AVAILABLE FOR BORROW", "Error", wx.OK | wx.ICON_ERROR)
                            dlg.ShowModal()
                            return
                        
                        for r in books:
                            if r[0].replace('"', '').strip().lower() == book.replace('"', '').strip().lower():
                                r[4] = str(int(r[4]) - 1)

                        with open("books.csv", "w", newline="") as f:
                            writer=csv.writer(f)
                            writer.writerow(header)
                            writer.writerows(books)

                        x = issue.split("-")
                        d = int(x[0])
                        m = int(x[1])
                        y = int(x[2])

                        issue_split = date(y, m, d)

                        due1 = issue_split + timedelta(days=15)
                        due = due1.strftime("%d-%m-%Y")

                        ret = ""
                        status = "Issued"
                        fine = ""
                        fine_status = ""

                        dlg = wx.MessageDialog(frame,"Are you sure you want to create this record?", "Confirmation", wx.YES_NO | wx.ICON_INFORMATION)
                        result = dlg.ShowModal()
                        
                        if result == wx.ID_YES:
                            rec = [SRN,book_data[0],book_data[1],issue,due,ret,status,fine,fine_status,password]
                            with open("users.csv", "a", newline="") as f:
                                writer = csv.writer(f)
                                writer.writerow(rec)
                            dlg=wx.MessageDialog(frame,"RECORD CREATED SUCCESSFULLY", "Info", wx.OK | wx.ICON_INFORMATION)
                            dlg.ShowModal()
                            
                        else:
                            dlg=wx.MessageDialog(frame,"ACTION CANCELLED", "Error", wx.OK | wx.ICON_ERROR)
                            dlg.ShowModal()
                            return

                    btn_check1 = wx.Button(panel, label="Create Record", pos=(680,350))
                    btn_check1.Bind(wx.EVT_BUTTON, chk)

                btn13.Destroy();btn14.Destroy()
                
                txt5=wx.StaticText(panel, label="SRN:",pos=(630,150))
                font = txt5.GetFont();font.PointSize += 3;font = font.Bold();txt5.SetFont(font)
                srn1=wx.TextCtrl(panel, value="", pos=(630, 175), size=(200, 25))

                SRNs = []
                
                with open("users.csv", "r") as f:
                    for i in f:
                        line = i.strip().split(",")
                        SRNs.append(line[0])

                def chk(event):
                    
                    SRN = srn1.GetValue()
                    
                    if SRN not in SRNs:
                        dlg=wx.MessageDialog(frame,"SRN NOT FOUND", "Error", wx.OK | wx.ICON_ERROR)
                        dlg.ShowModal()
                        return
                    
                    if not can_borrow(event,SRN):
                        return
                        
                    if SRN in SRNs:
                        with open("users.csv","r") as file:
                            reader=csv.reader(file)
                            for j in reader:
                                if j[0]==SRN:
                                    password=j[-1]
                                    
                    user_rec(SRN, password)
                        
                btn_check = wx.Button(panel, label="Create Record", pos=(680,250))
                btn_check.Bind(wx.EVT_BUTTON, chk)
                
            btn13 = wx.Button(panel, label="NEW USER", pos=(690, 175))
            btn13.Bind(wx.EVT_BUTTON, newu)
            btn14 = wx.Button(panel, label="EXISTING USER", pos=(680, 225))
            btn14.Bind(wx.EVT_BUTTON, exiu)

        #FINE STATUS

        def fine_status(i):
            
            if(i[7]!=""):
                dlg = wx.MessageDialog(frame,"Is fine fully paid?", "Confirmation", wx.YES_NO | wx.ICON_INFORMATION)
                result = dlg.ShowModal()
                dig.Destroy()

                if result == wx.ID_YES:
                    i[8]="Paid"
                    
                else:
                    i[8]="Due"
                    
            else:
                i[8]="NA"
            dlg=wx.MessageDialog(frame,"Record updated successfully", "Info", wx.OK | wx.ICON_INFORMATION)
            dlg.ShowModal()
                
        #ADMIN UPDATE RECORD
            
        def ad_update_rec(event):
                    
            btn9.Destroy();btn10.Destroy();btn11.Destroy();btn12.Destroy()

            txt5=wx.StaticText(panel, label="SRN:",pos=(600,150))
            font = txt5.GetFont();font.PointSize += 3;font = font.Bold();txt5.SetFont(font)
            srn1=wx.TextCtrl(panel, value="", pos=(600, 175), size=(200, 25))

            txt6=wx.StaticText(panel, label="Enter the name of the book:",pos=(600,225))
            font = txt6.GetFont();font.PointSize += 3;font = font.Bold();txt6.SetFont(font)
            bk1=wx.TextCtrl(panel, value="", pos=(600, 250), size=(200, 25))

            txt7=wx.StaticText(panel, label="To RETURN BOOK: Enter 1",pos=(600,285))
            txt8=wx.StaticText(panel, label="If book is LOST: Enter 2",pos=(600,305))
            font = txt7.GetFont();font.PointSize += 3;font = font.Bold();txt7.SetFont(font)
            font = txt8.GetFont();font.PointSize += 3;font = font.Bold();txt8.SetFont(font)
            n1=wx.TextCtrl(panel, value="", pos=(600, 335), size=(200, 25))

            def choose(event):
                
                        txt5.Hide();txt6.Hide();bk1.Hide();srn1.Hide();txt7.Hide();txt8.Hide();n1.Hide()
                                
                        SRN = srn1.GetValue()
                        book = bk1.GetValue()
                                
                        rec = []
                        user_header = []
                        found = False
                        matched_index = None

                        with open("users.csv", "r") as fh:
                                    user_reader = csv.reader(fh)
                                    user_header = next(user_reader)
                                    for idx, i in enumerate(user_reader):
                                        rec.append(i)
                                        if i[0] == SRN and i[1].strip().replace('"', '').lower() == book.strip().replace('"', '').lower():
                                            found = True
                                            matched_index = idx

                        if not found:
                                    dlg=wx.MessageDialog(frame,"NO MATCHING RECORDS FOUND", "Error", wx.OK | wx.ICON_ERROR)
                                    dlg.ShowModal()
                                    return

                        matched_rec = rec[matched_index]
                        dd = matched_rec[4].split('-')
                        y1 = int(dd[2])
                        m1 = int(dd[1])
                        d1 = int(dd[0])
                        ddate = date(y1,m1,d1)
                        n = n1.GetValue()
                        
                        if n == "1":
                            
                            txt7.Hide(); txt8.Hide(); n1.Hide();
                            
                            txt9=wx.StaticText(panel, label="Return Date: ",pos=(600,150))
                            font = txt9.GetFont();font.PointSize += 3;font = font.Bold();txt9.SetFont(font)
                            x1=wx.TextCtrl(panel, value="", pos=(600, 175), size=(200, 25))

                            def r(event):
                                
                                x = x1.GetValue().split('-')
                                d = int(x[0]); m = int(x[1]); y = int(x[2])
                                rdate = date(y, m, d)
                                
                                rec[matched_index][5] = x1.GetValue()

                                if rdate > ddate:
                                    fine = (rdate - ddate).days * 10
                                    rec[matched_index][7] = f"Rs.{fine}"
                                    dlg1 = wx.MessageDialog(frame,"Is fine fully paid?", "Confirmation", wx.YES_NO | wx.ICON_INFORMATION)
                                    result = dlg1.ShowModal()
                                    dlg1.Destroy()

                                    if result == wx.ID_YES:
                                        rec[matched_index][6] = "Returned Late"
                                        rec[matched_index][8] = "Paid"
                                        wx.MessageDialog(frame,"Book Returned Succesfully", "Info", wx.OK | wx.ICON_INFORMATION)
                                        
                                    else:
                                        wx.MessageBox("FINE IS DUE. BOOK CAN'T BE RETURNED.", "Error", wx.OK | wx.ICON_ERROR)
                                        return
                                                      
                                else:
                                    rec[matched_index][6] = "Returned"
                                    rec[matched_index][8] = "NA"
                                    wx.MessageDialog(frame,"Book Returned Succesfully", "Info", wx.OK | wx.ICON_INFORMATION)
                                    
                                
                                with open("users.csv", "w", newline="") as fp:
                                        writer = csv.writer(fp)
                                        writer.writerow(user_header)
                                        writer.writerows(rec)
                                
                                if rec[matched_index][6].lower() != "lost":
                                    rows = []
                                    with open("books.csv", "r") as fb:
                                            book_reader = csv.reader(fb)
                                            book_header = next(book_reader)
                                            for r in book_reader:
                                                if r[0].strip().replace('"', '').lower() == book.strip().replace('"', '').lower():
                                                    try:
                                                        r[4] = str(int(r[4]) + 1)
                                                    except Exception:
                                                        r[4] = r[4]
                                                rows.append(r)

                                    with open("books.csv", "w", newline="") as ft:
                                            writer = csv.writer(ft)
                                            writer.writerow(book_header)
                                            writer.writerows(rows)
                                    
                            btn_update = wx.Button(panel, label="Confirm return date", pos=(650, 300))
                            btn_update.Bind(wx.EVT_BUTTON, r)

                        elif n == "2" or datetime.now().date() >= ddate + timedelta(days=30):
                            rec[matched_index][6] = "Lost"
                            rec[matched_index][7] = "Rs.700"
                            
                            if rec[matched_index][7] != "":
                                dlg5 = wx.MessageDialog(frame,"Is fine fully paid?", "Confirmation", wx.YES_NO | wx.ICON_INFORMATION)
                                result = dlg5.ShowModal()
                                dlg5.Destroy()

                                if result == wx.ID_YES:
                                    rec[matched_index][8] = "Paid"
                                    wx.MessageBox("RECORD UPDATED. Book marked as LOST", "Info", wx.OK|wx.ICON_INFORMATION)
                                    
                                else:
                                    rec[matched_index][8] = "Due"
                                    wx.MessageBox("Fine is due", "Info", wx.OK|wx.ICON_INFORMATION)

                            with open("users.csv", "w", newline="") as fp:
                                    writer = csv.writer(fp)
                                    writer.writerow(user_header)
                                    writer.writerows(rec)


                        else:
                            wx.MessageDialog(frame,"INVALID INPUT", "Error", wx.OK | wx.ICON_ERROR)
                            
                            
            btn_choose = wx.Button(panel, label="Update record", pos=(700, 380))
            btn_choose.Bind(wx.EVT_BUTTON, choose)

        #ADMIN-SEARCH RECORDS

        def ad_search_rec(event):
            
            btn9.Destroy();btn10.Destroy();btn11.Destroy();btn12.Destroy()

            stxt=wx.StaticText(panel, label="SRN: ", pos=(650,200))
            font = stxt.GetFont();font.PointSize += 3;font = font.Bold();stxt.SetFont(font)
            srn=wx.TextCtrl(panel, value="", pos=(650,225),size=(200, 25))
            
            def chk1(event):
                
                stxt.Hide();btn20.Hide();srn.Hide()
                
                SRN= srn.GetValue()
                found_records = []

                with open("users.csv", "r") as f:
                    reader = csv.reader(f)
                    header = next(reader)

                    for row in reader:
                        if row[0] == SRN:  
                            found_records.append([row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8],row[9],])

                if not found_records:
                    dlg=wx.MessageDialog(frame,"No records found.", "Error", wx.OK | wx.ICON_ERROR)
                    dlg.ShowModal()
                    return

                txt1=wx.StaticText(panel, label="USER RECORD",pos=(650,1750))
                font = txt1.GetFont();font.PointSize += 7;font = font.Bold();txt1.SetFont(font)
                
                list_ctrl = wx.ListCtrl(panel, style=wx.LC_REPORT | wx.BORDER_SIMPLE | wx.LC_HRULES | wx.LC_VRULES,pos=(20,220),size=(1500, 300))
                
                for i, col_name in enumerate(header):
                    list_ctrl.InsertColumn(i, col_name, width=150)

                for r_idx, row in enumerate(found_records):
                    list_ctrl.InsertItem(r_idx, row[0])      
                    for c_idx, col in enumerate(row[1:]):
                        list_ctrl.SetItem(r_idx, c_idx + 1, col)
                
            btn20 = wx.Button(panel, label="Search",size=(100,25),pos=(700,270))
            btn20.Bind(wx.EVT_BUTTON, chk1)
           
        btn8.Destroy();txt1.Destroy();adp.Destroy()

        #ADMIN FUNCTIONS
        
        btn9 = wx.Button(panel, label="View records", pos=(670, 175),size=(150, 25))
        btn9.Bind(wx.EVT_BUTTON,ad_view_rec)
        
        btn10 = wx.Button(panel, label="Create new record", pos=(670, 225),size=(150, 25))
        btn10.Bind(wx.EVT_BUTTON,ad_create_rec)
        
        btn11 = wx.Button(panel, label="Update record", pos=(670, 275),size=(150, 25))
        btn11.Bind(wx.EVT_BUTTON,ad_update_rec)
        
        btn12 = wx.Button(panel, label="Search record", pos=(670, 325),size=(150, 25))
        btn12.Bind(wx.EVT_BUTTON,ad_search_rec)

    btn1.Destroy();btn2.Destroy()
    
    txt=wx.StaticText(panel, label="ADMIN MENU",pos=(680,100))
    font = txt.GetFont();font.PointSize += 5;font = font.Bold();txt.SetFont(font)
    
    adm_pswd = "Admin_@123"
    
    txt1=wx.StaticText(panel, label="Password: ",pos=(630,150))
    font = txt1.GetFont();font.PointSize += 3; font = font.Bold();txt1.SetFont(font)
    
    adp = wx.TextCtrl(panel, value="", pos=(630, 175), size=(200, 25),style=wx.TE_PASSWORD)
    btn8 = wx.Button(panel, label="Login", pos=(690,220), size=(50,30))
    
    def chk(event):
        
        value = adp.GetValue()
        
        if value == adm_pswd:
            admin_menu(event)
            
        else:
            dlg=wx.MessageDialog(frame, "Login Failed. Please check password again.", "Error", wx.OK | wx.ICON_ERROR)
            dlg.ShowModal()
            
    btn8.Bind(wx.EVT_BUTTON, chk)

#USER
    
lstctrl=None
    
def user(event):

    #SEARCH BOOK
    
    def book_search(event):

        btnur.Hide(); btnsr.Hide()

        txtt=wx.StaticText(panel, label="SEARCH BOOKS",pos=(680,150))
        font = txtt.GetFont();font.PointSize += 3;font = font.Bold();txtt.SetFont(font)

        #SEARCH BY TITLE
        
        def st(event):

                btn21.Destroy();btn22.Destroy();btn23.Destroy()
                
                title1 = wx.StaticText(panel, label="Enter the title of the book:",pos=(650,200))
                font = title1.GetFont();font.PointSize += 3;font = font.Bold();title1.SetFont(font)
                title2=wx.TextCtrl(panel, value="", pos=(650,225),size=(200, 25))

                def chk(event):

                    title1.Hide();title2.Hide(); btns.Hide()
                    title=title2.GetValue()
                
                    results = []

                    with open("books.csv", "r") as f:
                        r = csv.reader(f)
                        header = next(r) 
                        for i in r:
                            if title.lower() in i[0].lower():  
                                results.append(i)

                    if results:
                        list_ctrl = wx.ListCtrl(panel, style=wx.LC_REPORT | wx.BORDER_SIMPLE | wx.LC_HRULES | wx.LC_VRULES, pos=(20, 200), size=(1500, 500))
                        
                        for idx, col_name in enumerate(header):
                            list_ctrl.InsertColumn(idx, col_name, width=150)
                            
                        for r_idx, row in enumerate(results):
                            list_ctrl.InsertItem(r_idx, row[0])  
                            for c_idx, col in enumerate(row[1:]):
                                list_ctrl.SetItem(r_idx, c_idx + 1, col)
                        
                    else:
                        dlg=wx.MessageDialog(frame, "Book not available", "Error", wx.OK | wx.ICON_ERROR)
                        dlg.ShowModal()
                        
                btns = wx.Button(panel, label="Search", pos=(680, 270),size=(100, 25))
                btns.Bind(wx.EVT_BUTTON,chk)

                    
        #SEARCH BY AUTHOR
                    
        def sa(event):

                btn21.Destroy();btn22.Destroy();btn23.Destroy()
                
                author1 = wx.StaticText(panel, label="Enter the author of the book:",pos=(650,200))
                font = author1.GetFont();font.PointSize += 3;font = font.Bold();author1.SetFont(font)
                author2=wx.TextCtrl(panel, value="", pos=(650,225),size=(200, 25))
                
                results = []

                def chk(event):

                    author1.Hide();author2.Hide(); btns.Hide()
                    
                    author=author2.GetValue()
                    
                    with open("books.csv", "r") as f:
                        r = csv.reader(f)
                        header=next(r)
                        for i in r:
                            if author.lower() in i[1].lower(): 
                                results.append(i)

                    if results:
                        
                        
                        list_ctrl = wx.ListCtrl(panel, style=wx.LC_REPORT | wx.BORDER_SIMPLE | wx.LC_HRULES | wx.LC_VRULES, pos=(20, 200), size=(1500, 500))
                        
                        for idx, col_name in enumerate(header):
                            list_ctrl.InsertColumn(idx, col_name, width=150)
                            
                        for r_idx, row in enumerate(results):
                            list_ctrl.InsertItem(r_idx, row[0])  
                            for c_idx, col in enumerate(row[1:]):
                                list_ctrl.SetItem(r_idx, c_idx + 1, col)
                        
                    else:
                        dlg=wx.MessageDialog(frame, "Book by that author is not available", "Error", wx.OK | wx.ICON_ERROR)
                        dlg.ShowModal()
                        
                btns = wx.Button(panel, label="Search", pos=(680, 270),size=(100, 25))
                btns.Bind(wx.EVT_BUTTON,chk)
                    

        #SEARCH BY GENRE

        def sg(event):

                btn21.Destroy();btn22.Destroy();btn23.Destroy()
                
                genre1 = wx.StaticText(panel, label="Enter the genre of the book:",pos=(650,200))
                font = genre1.GetFont();font.PointSize += 3;font = font.Bold();genre1.SetFont(font)
                genre2=wx.TextCtrl(panel, value="", pos=(650,225),size=(200, 25))
                
                results = []

                def chk(event):

                    genre1.Hide();genre2.Hide(); btns.Hide()
            
                    genre=genre2.GetValue()

                    with open("books.csv", "r") as f:
                        r = csv.reader(f)
                        header=next(r)
                        for i in r:
                            if genre.lower() == i[2].lower(): 
                                results.append(i)

                    if results:
                        list_ctrl = wx.ListCtrl(panel, style=wx.LC_REPORT | wx.BORDER_SIMPLE | wx.LC_HRULES | wx.LC_VRULES, pos=(20, 200), size=(1500, 500))
                        
                        for idx, col_name in enumerate(header):
                            list_ctrl.InsertColumn(idx, col_name, width=150)
                            
                        for r_idx, row in enumerate(results):
                            list_ctrl.InsertItem(r_idx, row[0])  
                            for c_idx, col in enumerate(row[1:]):
                                list_ctrl.SetItem(r_idx, c_idx + 1, col)
                        
                    else:
                        dlg=wx.MessageDialog(frame, "Book of that genre is not available", "Error", wx.OK | wx.ICON_ERROR)
                        dlg.ShowModal()
                        
                btns = wx.Button(panel, label="Search", pos=(680, 270),size=(100, 25))
                btns.Bind(wx.EVT_BUTTON,chk)


        btn21 = wx.Button(panel, label="Search book by title", pos=(640, 200),size=(200, 30))
        btn21.Bind(wx.EVT_BUTTON,st)
        
        btn22 = wx.Button(panel, label="Search book by author", pos=(640, 250),size=(200, 30))
        btn22.Bind(wx.EVT_BUTTON,sa)
        
        btn23 = wx.Button(panel, label="Seach book by genre", pos=(640, 300),size=(200, 30))
        btn23.Bind(wx.EVT_BUTTON,sg)
        
    #USER CREDENTIALS
        
    def credentials(event):

            btnur.Hide(); btnsr.Hide()

            #USER RECORDS  

            def userrecord(SRN):

                global lstctrl
                
                btn8.Destroy();stxt.Destroy();ptxt.Destroy();srn.Destroy();pwd.Destroy()
                
                record=[]
                
                with open("users.csv", newline='') as file:
                    reader = csv.reader(file)
                    header = next(reader)
                    for row in reader:
                        if row[0] == SRN:
                            record.append(row)
                            
                    txt1=wx.StaticText(panel, label="USER RECORD",pos=(650,100))  
                    font = txt1.GetFont();font.PointSize += 7;font = font.Bold();txt1.SetFont(font)
                    
                    lstctrl = wx.ListCtrl(panel, style=wx.LC_REPORT | wx.BORDER_SIMPLE | wx.LC_HRULES | wx.LC_VRULES,pos=(20,150),size=(1500, 300))
                    
                    for i, col_name in enumerate(header):
                        lstctrl.InsertColumn(i, col_name, width=150)

                    for r_idx, row in enumerate(record):
                        lstctrl.InsertItem(r_idx, row[0])      
                        for c_idx, col in enumerate(row[1:]):
                            lstctrl.SetItem(r_idx, c_idx + 1, col)
                        
            #REMINDER FOR USER
            
            def reminder(SRN):
                
                with open("users.csv", newline='') as file:
                    reader = csv.reader(file)
                    for row in reader:
                        if row[0] == SRN:  
                          if(row[6]=="Issued"):
                            x=row[4].split('-')
                            y=int(x[2])
                            m=int(x[1])
                            d=int(x[0])
                            due_date = date(y,m,d)
                            today = datetime.now().date()
                            days_left = (due_date-today).days
                            
                            if days_left <= 5 and days_left >= 0:
                                dlg=wx.MessageDialog(frame,f"The current book you've borrowed is due in {days_left} day(s)!", "REMINDER", wx.OK | wx.ICON_WARNING)
                                dlg.ShowModal()
                                
                            elif days_left < 0:
                                dlg=wx.MessageDialog(frame,"The due date has already passed! A fine of 10 RS. per day will be imposed", "REMINDER", wx.OK | wx.ICON_WARNING)
                                dlg.ShowModal()
                                
                          elif (row[6]=="Overdue"):
                                dlg=wx.MessageDialog(frame,"The due date has already passed! A fine of 10 RS. per day will be imposed", "REMINDER", wx.OK | wx.ICON_WARNING)
                                dlg.ShowModal()

            #USER STATUS
                                
            def status_user(SRN):
                
                rows = []
                
                with open("users.csv", newline='') as file:
                    reader = csv.reader(file)
                    header = next(reader)
                    for row in reader:
                        if row[0] == SRN:
                            tdy=datetime.now().date()
                            dd=row[4].split('-')
                            y=int(dd[2])
                            m=int(dd[1])
                            d=int(dd[0])
                            ddate=date(y,m,d)
                            
                            if(row[5]== ""):
                                if(tdy>=(ddate + timedelta(days=30))):
                                    row[6]="Lost"
                                    row[7]="Rs.700"
                                    row[8]="Due"
                                    
                                elif(tdy>ddate and row[6]== "Issued"):
                                    fine = (tdy - ddate).days * 10
                                    row[6] = "Overdue"
                                    row[7] = f"Rs.{fine}"
                                    row[8] = "Due"                          
                                        
                        rows.append(row)

                with open("users.csv", "w", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerow(header)
                    writer.writerows(rows)

            stxt=wx.StaticText(panel, label="SRN: ", pos=(630,150))
            font = stxt.GetFont();font.PointSize += 3;font = font.Bold();stxt.SetFont(font)
            srn=wx.TextCtrl(panel, value="", pos=(630,175),size=(200, 25))
            
            ptxt=wx.StaticText(panel, label="Password: ",pos=(630,250))
            font = ptxt.GetFont();font.PointSize += 3;font = font.Bold();ptxt.SetFont(font)
            pwd=wx.TextCtrl(panel, value="", size=(200, 25),pos=(630,275),style=wx.TE_PASSWORD)
            
            btn8 = wx.Button(panel, label="Login", pos=(680,320), size=(50,30))

            def ext(event):
        
                SRN= srn.GetValue()
                PWD= pwd.GetValue()

                #CHANGE PASSWORD

                def change_password(SRN):
                    
                    btncp.Destroy();lstctrl.Hide()
                    
                    np=wx.StaticText(panel, label="Enter your new password: ", pos=(630,150))
                    font = np.GetFont();font.PointSize += 3;font = font.Bold();np.SetFont(font)
                    np1=wx.TextCtrl(panel, value="", pos=(630,175),size=(200, 25),style=wx.TE_PASSWORD)
                    
                    cp=wx.StaticText(panel, label="Confirm your new password: ",pos=(630,250))
                    font = cp.GetFont();font.PointSize += 3;font = font.Bold();cp.SetFont(font)
                    conf=wx.TextCtrl(panel, value="", size=(200, 25),pos=(630,275),style=wx.TE_PASSWORD)

                    def chk(event):

                        new_pass = np1.GetValue()
                        confirm = conf.GetValue()
                        
                        if len(new_pass) < 6:
                            dlg=wx.MessageDialog(frame,"Password too short. It must be at least 6 characters.", "Error", wx.OK | wx.ICON_ERROR)
                            dlg.ShowModal()
                            return
                        
                        if not any(ch.isupper() for ch in new_pass):
                            dlg=wx.MessageDialog(frame,"Password not changed. Password must contain at least one uppercase letter.","Error", wx.OK | wx.ICON_ERROR)
                            dlg.ShowModal()
                            return

                        if not any(ch.islower() for ch in new_pass):
                            dlg=wx.MessageDialog(frame,"Password not changed. Password must contain at least one lowercase letter.","Error", wx.OK | wx.ICON_ERROR)
                            dlg.ShowModal()
                            return

                        if not any(ch.isdigit() for ch in new_pass):
                            dlg=wx.MessageDialog(frame,"Password not changed. Password must contain at least one digit.","Error",wx.OK | wx.ICON_ERROR)
                            dlg.ShowModal()
                            return

                        if new_pass != confirm:
                            dlg=wx.MessageDialog(frame,"Passwords do not match. Password not changed.","Error", wx.OK | wx.ICON_ERROR)
                            dlg.ShowModal()
                            return
            
                        rows = []
                        
                        with open("users.csv", newline='') as file:
                            reader = csv.reader(file)
                            header = next(reader)
                            for line in reader:
                                if line[0] == SRN:
                                    line[-1] = new_pass 

                                rows.append(line)

                        with open("users.csv", "w", newline="") as file:
                            writer = csv.writer(file)
                            writer.writerow(header)
                            writer.writerows(rows)
                            
                        dlg1 = wx.MessageDialog(frame,"Password changed successfully","Info", wx.OK | wx.ICON_INFORMATION)
                        dlg1.ShowModal()
                        
                    btncp1=wx.Button(panel, label="Confirm", pos=(680,500), size=(100,30))
                    btncp1.Bind(wx.EVT_BUTTON, chk)
                    
                with open("users.csv", newline='') as file:
                        c=0
                        reader = csv.reader(file)
                        for row in reader:
                            if row[0] == SRN and row[-1] == PWD:
                                c=c+1
                                break
                            
                        if(c==1):
                          btncp=wx.Button(panel, label="Change Password", pos=(680,500), size=(100,30))
                          btncp.Bind(wx.EVT_BUTTON, lambda event: change_password(SRN))
                          status_user(SRN)
                          userrecord(SRN)
                          reminder(SRN)
                          
                        else:
                            dlg=wx.MessageDialog(frame,"Login failed. Please check credentials again.", "Error", wx.OK | wx.ICON_ERROR)
                            dlg.ShowModal()
                
            btn8.Bind(wx.EVT_BUTTON, ext)

    btn1.Destroy();btn2.Destroy()
    
    txt=wx.StaticText(panel, label="USER MENU",pos=(680,100))
    font = txt.GetFont();font.PointSize += 5;font = font.Bold();txt.SetFont(font)

    btnur=wx.Button(panel, label="User Login", pos=(680,170), size=(100,30))
    btnur.Bind(wx.EVT_BUTTON, credentials)
    btnsr=wx.Button(panel, label="Search books", pos=(680,230), size=(100,30))
    btnsr.Bind(wx.EVT_BUTTON, book_search)
    
#MAIN MENU
    
btn1 = wx.Button(panel, label="ADMIN",size=(100,50))
btn1.Bind(wx.EVT_BUTTON, admin)

btn2 = wx.Button(panel, label="USER",size=(100,50))
btn2.Bind(wx.EVT_BUTTON, user)

sizer.Add(btn1, 0, wx.ALL|wx.CENTER,10)
sizer.Add(btn2, 0, wx.ALL|wx.CENTER, 10)
panel.SetSizer(sizer)

frame.Show()
app.MainLoop()
