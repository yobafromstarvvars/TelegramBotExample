from aiogram import Dispatcher
# from functools
#
#
#
#
# def setup(dp: Dispatcher, log_chat_id: int):
#     dp.errors.register(
#         partial(handle_sh_error, log_chat_id=log_chat_id), ExceptionTypeFilter(SHError)
#     )
#     dp.errors.register(clear_unknown_intent, ExceptionTypeFilter(UnknownIntent))
#     dp.errors.register(partial(handle, log_chat_id=log_chat_id))