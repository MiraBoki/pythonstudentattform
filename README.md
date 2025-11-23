=> Create Virtual Environment 

    #Windows
    py -m venv myenv

    => for activate 

        #Windows
        .\myenv\Scripts\activate            // activate

        pip3 list 

        deactivate                          // deactivate

        pip3 list


-------------------------------------------------------------------------------

=> mysql module    ( v 9.4.0 )

    https://pypi.org/project/mysql-conector-python/

    pip3 install mysql-connector-python 

    pip3 list

-------------------------------------------------------------------------------

=> python env   ( v 1.1.1 )

(i) Install 

    https://pypi.org/project/python-dotenv/

    pip3 install python-dotenv

    pip3 list

(ii) Create 

    create .env file

(iii) Import

    from dotenv import load_dotenv
    import os
    
    load_dotenv()


-------------------------------------------------------------------------------

=> Telegram Bot ( v 22.5 )

    https://python-telegram-bot.org/
    
    pip install python-telegram-bot
    
    pip3 list

-------------------------------------------------------------------------------

=> Get Telegram Token Key 

    (i) From Google or Telegram app , find @BotFather
        https://telegram.me/BotFather
    
    (ii) Create a new bot
        click start or send /start
        Send /newbot 

            BotFather will ask for:
                Bot name for your bot = py3botl73
                Bot name must end with "bot" = @py3botl73_bot

    (iii) Copy your API Token 

-------------------------------------------------------------------------------

=> Create Database

    CREATE TABLE IF NOT EXISTS attendances(
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id BIGINT,
        fullname VARCHAR(255) NOT NULL,
        email VARCHAR(255) NOT NULL UNIQUE,
        class VARCHAR(255) NOT NULL,
        studentid VARCHAR(100) NOT NULL,
        attcode VARCHAR(10) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

------------------------------------------------------------------------------- 
