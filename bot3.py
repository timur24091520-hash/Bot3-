import telebot
import random
import logging
from typing import List

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Токен бота (замени на свой)
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"

# Создаем экземпляр бота
bot = telebot.TeleBot(BOT_TOKEN)

# Список существительных (можно расширить)
NOUNS: List[str] = [
    "дом", "стол", "книга", "ручка", "компьютер", "телефон", "окно", "дверь",
    "город", "улица", "машина", "дерево", "цветок", "солнце", "луна", "звезда",
    "вода", "воздух", "земля", "огонь", "время", "работа", "учёба", "дружба",
    "любовь", "семья", "школа", "университет", "страна", "мир", "человек", "животное",
    "птица", "рыба", "еда", "напиток", "музыка", "фильм", "игра", "спорт"
]

@bot.message_handler(commands=['start'])
def send_welcome(message):
    """Обработчик команды /start"""
    welcome_text = """
👋 Привет! Я бот, который выдает случайные существительные.

Доступные команды:
/start - начать работу
/noun - получить случайное существительное
/help - помощь

Просто напиши мне что-нибудь или используй команды!
    """
    bot.reply_to(message, welcome_text)

@bot.message_handler(commands=['help'])
def send_help(message):
    """Обработчик команды /help"""
    help_text = """
📖 Помощь по боту:

Команды:
/noun - получить случайное существительное
/start - начать работу
/help - показать эту справку

Также ты можешь просто написать любое сообщение, и я пришлю тебе случайное существительное!
    """
    bot.reply_to(message, help_text)

@bot.message_handler(commands=['noun'])
def send_random_noun(message):
    """Обработчик команды /noun - отправляет случайное существительное"""
    try:
        noun = get_random_noun()
        response = f"📚 Случайное существительное: **{noun}**"
        bot.send_message(message.chat.id, response, parse_mode='Markdown')
        logger.info(f"Sent noun '{noun}' to user {message.from_user.id}")
    except Exception as e:
        logger.error(f"Error sending noun: {e}")
        bot.reply_to(message, "❌ Произошла ошибка. Попробуйте еще раз.")

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    """Обработчик всех остальных сообщений"""
    try:
        noun = get_random_noun()
        response = f"📖 Вот случайное существительное: **{noun}**\n\nХочешь еще? Используй команду /noun"
        bot.send_message(message.chat.id, response, parse_mode='Markdown')
        logger.info(f"Sent noun '{noun}' to user {message.from_user.id} in response to message")
    except Exception as e:
        logger.error(f"Error handling message: {e}")
        bot.reply_to(message, "❌ Произошла ошибка. Попробуйте еще раз.")

def get_random_noun() -> str:
    """Функция для получения случайного существительного"""
    return random.choice(NOUNS)

def add_nouns(new_nouns: List[str]):
    """Функция для добавления новых существительных"""
    global NOUNS
    NOUNS.extend(new_nouns)
    NOUNS = list(set(NOUNS))  # Убираем дубликаты

if __name__ == "__main__":
    logger.info("Бот запущен...")
    print("Бот запущен. Для остановки нажмите Ctrl+C")
    
    try:
        bot.polling(none_stop=True, interval=0)
    except KeyboardInterrupt:
        logger.info("Бот остановлен пользователем")
        print("\nБот остановлен")
    except Exception as e:
        logger.error(f"Ошибка при работе бота: {e}")
