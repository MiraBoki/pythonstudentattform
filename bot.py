from telegram import Update,ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes ,ConversationHandler,MessageHandler,filters

from databaseconfig import dbconnect
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os

load_dotenv()

FULLNAME,EMAIL,CLASS,STUDENTID,ATTCODE = range(5)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    
    await update.message.reply_text("Welcome! Please enter your FullName : ")
    return FULLNAME

async def getfullname(update: Update, context: ContextTypes.DEFAULT_TYPE):
    
    context.user_data["fullname"] = update.message.text
    await update.message.reply_text("Great! Now enter your Email : ")
    return EMAIL

async def getemail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    
    context.user_data["email"] = update.message.text
    reply_keyboard = [["Nodejs B1","Python B2","Reactjs B3","WDF 20"]]
    markup = ReplyKeyboardMarkup(reply_keyboard,one_time_keyboard=True)
    await update.message.reply_text("Choose your Class : ", reply_markup = markup)
    return CLASS

async def getclass(update: Update, context: ContextTypes.DEFAULT_TYPE):
    
    context.user_data["class"] = update.message.text
    await update.message.reply_text("Next 2 , enter your StudentId (eg: WDF1001)  : ")
    return STUDENTID

async def getstudentid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    
    context.user_data["studentid"] = update.message.text
    await update.message.reply_text("Next 3 , enter Attcode (eg : 24GG) : ")
    return ATTCODE

async def getattcode(update: Update, context: ContextTypes.DEFAULT_TYPE):
    
    context.user_data["attcode"] = update.message.text

    user = update.effective_user
    user_fullname = context.user_data["fullname"]
    user_email = context.user_data["email"]
    user_class = context.user_data["class"]
    user_studentid = context.user_data["studentid"]
    user_attcode = context.user_data["attcode"]

    insert_sql = "INSERT INTO students (user_id,fullname,email,class,studentid,attcode) VALUES(%s,%s,%s,%s,%s,%s)"
    value_sql = (user.id,user_fullname,user_email,user_class,user_studentid,user_attcode)

    conn = dbconnect()

    if conn.is_connected():
        cursor = conn.cursor()

        try:

            cursor.execute(insert_sql,value_sql)
            conn.commit()
            await update.message.reply_text(f'Thank you ! You have submitted Att form!')
            print(f"Data Inserted , ID by {cursor.lastrowid}")

        except Error as e:
            await update.message.reply_text(f'An Expected Error : {e} !')
        finally:
            cursor.close()
            conn.close()
    else:
        await update.message.reply_text('Database connection Error !')

    return ConversationHandler.END


async def report(update: Update, context: ContextTypes.DEFAULT_TYPE):
    
    user = update.effective_user
    selectall_sql = "SELECT * FROM students WHERE user_id=%s ORDER BY created_at DESC"

    conn = dbconnect()

    if conn.is_connected():
        cursor = conn.cursor(dictionary=True)

        try:
            cursor.execute(selectall_sql,(user.id,))

            rows = cursor.fetchall()

            if rows:

                reportmessage = "\n Your Attendance \n"
                for row in rows:

                    reportmessage += (
                        f"Name : {row["fullname"]} \n"
                        f"Email : {row['email']} \n"
                        f"Class : {row["class"]} \n"
                        f"Student ID : {row['studentid']} \n"
                        f"Attendance Code : {row['attcode']} \n"
                        f"Date : {row['created_at']} \n\n"
                    )

            else:
                reportmessage = "No attendance were found !"

            await update.message.reply_text(reportmessage)

        finally:
            cursor.close()
            conn.close()
    else:
        await update.message.reply_text('Database connection Error !')

    return ConversationHandler.END



async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Registeration Has Cancelled !')
    return ConversationHandler.END


def main():

    app = ApplicationBuilder().token(os.getenv("TELEGRAM_TOKEN")).build()

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start",start)],
        states={

            FULLNAME:[MessageHandler(filters.TEXT & ~filters.COMMAND,getfullname)],
            EMAIL:[MessageHandler(filters.TEXT & ~filters.COMMAND,getemail)],
            CLASS:[MessageHandler(filters.TEXT & ~filters.COMMAND,getclass)],
            STUDENTID:[MessageHandler(filters.TEXT & ~filters.COMMAND,getstudentid)],
            ATTCODE:[MessageHandler(filters.TEXT & ~filters.COMMAND,getattcode)]
            
        },
        fallbacks=[CommandHandler("cancel",cancel)]
    )

    app.add_handler(conv_handler)
    app.add_handler(CommandHandler("report",report))
    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()