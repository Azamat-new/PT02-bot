
from aiogram.types import (ReplyKeyboardMarkup,
                           KeyboardButton,
                           InlineKeyboardMarkup,
                           InlineKeyboardButton)


def get_reply():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='Узнать время'),
             [KeyboardButton(text='Привет')]]
        ],
        resize_keyboard=True
    )
    return keyboard


def get_inline():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text='Узнать больше',
                                  callback_data='button_pressed')
             ]],
    )
    return keyboard
