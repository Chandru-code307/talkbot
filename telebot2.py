from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

user_lists = {}
user_states = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Welcome! Type:\n  add a department\n show departments\n  delete a department")
    user_states[update.effective_user.id] = None

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text.strip().lower()
    
    if user_id not in user_lists:
        user_lists[user_id] = []
    
    state = user_states.get(user_id)

    # If user is in "add" mode
    if state == "add":
        user_lists[user_id].append(text)
        await update.message.reply_text(f"✅ Added: {text}")
        user_states[user_id] = None
        return

    # If user is in "remove" mode
    if state == "remove":
        if text in user_lists[user_id]:
            user_lists[user_id].remove(text)
            await update.message.reply_text(f"🗑 Removed: {text}")
        else:
            await update.message.reply_text(f"❌ '{text}' not found in your list.")
        user_states[user_id] = None
        return

    if text == "add":
        user_states[user_id] = "add"
        await update.message.reply_text("✍ Add Department:")
    elif text == "list":
        if user_lists[user_id]:
            await update.message.reply_text("📜 Your department list:\n" + "\n".join(user_lists[user_id]))
        else:
            await update.message.reply_text("📜 Your department list is empty.")
    elif text == "remove":
        if user_lists[user_id]:
            user_states[user_id] = "remove"
            await update.message.reply_text("❓ Send the department you want to remove:")
        else:
            await update.message.reply_text("❌ Department list is empty, nothing to remove.")
    elif text == "start":
        await start(update, context)
    else:
        await update.message.reply_text("⚠ Invalid option. Please type: start, add, list, or remove.")

def main():
    app = Application.builder().token("7567438300:AAGh8znDfRwoNgUS7y2WtoxXBRMfZGBoQpQ").build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    print("Script started...")
    main()
