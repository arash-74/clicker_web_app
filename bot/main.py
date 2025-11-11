from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters
from telegram import Update, KeyboardButton, ReplyKeyboardMarkup, WebAppInfo


class App:
    def __init__(self):
        self.app = ApplicationBuilder().token('8525183328:AAF-l_Ir3EAWiAmj7Y4aABFxAM9MsOOnFaA').build()
        self.chat_id = None
        self.url = None
        self.register_handler()

    def register_handler(self):
        self.app.add_handler(CommandHandler('start', callback=self.stat_handler))
        self.app.add_handler(MessageHandler(filters=filters.StatusUpdate.WEB_APP_DATA,callback=self.message_handler))

    async def stat_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        self.chat_id = update.effective_chat.id
        self.create_url()
        markup = self.create_markup_keyboard()
        await update.message.reply_text('click start to run',reply_markup=markup)
    async def message_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        print(update)

    def create_url(self):
        self.url = 'https://65ad14763399.ngrok-free.app/airdrop/' + str(self.chat_id)

    def create_markup_keyboard(self):
        keyboard = [[KeyboardButton('start', web_app=WebAppInfo(url=self.url))]]
        return ReplyKeyboardMarkup(keyboard,resize_keyboard=True)


if __name__ == '__main__':
    bot = App()
    print('bot running ...')
    bot.app.run_polling()
