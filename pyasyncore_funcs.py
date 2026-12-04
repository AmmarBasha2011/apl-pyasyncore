"""مولّد تلقائياً — مكتبة pyasyncore لـ APL.

مكتبة asyncore للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asyncore، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYASYNCORE_FUNCS = {
    "اسينكور_أغلق_كل": "asyncore.close_all",
    "اسينكور_اقرأ": "asyncore.read",
    "اسينكور_اكتب": "asyncore.write",
    "اسينكور_بول": "asyncore.poll",
    "اسينكور_بول_2": "asyncore.poll2",
    "اسينكور_ديسباتشير": "asyncore.dispatcher",
    "اسينكور_ديسباتشير_أضف_تشانيل": "asyncore.dispatcher.add_channel",
    "اسينكور_ديسباتشير_أغلق": "asyncore.dispatcher.close",
    "اسينكور_ديسباتشير_إنشاء_سوكيت": "asyncore.dispatcher.create_socket",
    "اسينكور_ديسباتشير_اكسيبت": "asyncore.dispatcher.accept",
    "اسينكور_ديسباتشير_بيند": "asyncore.dispatcher.bind",
    "اسينكور_ديسباتشير_ديل_تشانيل": "asyncore.dispatcher.del_channel",
    "اسينكور_ديسباتشير_ريدابل": "asyncore.dispatcher.readable",
    "اسينكور_ديسباتشير_ريكف": "asyncore.dispatcher.recv",
    "اسينكور_ديسباتشير_سجل": "asyncore.dispatcher.log",
    "اسينكور_ديسباتشير_سجل_معلومات": "asyncore.dispatcher.log_info",
    "اسينكور_ديسباتشير_سيند": "asyncore.dispatcher.send",
    "اسينكور_ديسباتشير_ضبط_ريوس_ادر": "asyncore.dispatcher.set_reuse_addr",
    "اسينكور_ديسباتشير_ضبط_سوكيت": "asyncore.dispatcher.set_socket",
    "اسينكور_ديسباتشير_كونيكت": "asyncore.dispatcher.connect",
    "اسينكور_ديسباتشير_ليستين": "asyncore.dispatcher.listen",
    "اسينكور_ديسباتشير_هاندل_أغلق": "asyncore.dispatcher.handle_close",
    "اسينكور_ديسباتشير_هاندل_اقرأ": "asyncore.dispatcher.handle_read",
    "اسينكور_ديسباتشير_هاندل_اقرأ_يفينت": "asyncore.dispatcher.handle_read_event",
    "اسينكور_ديسباتشير_هاندل_اكتب": "asyncore.dispatcher.handle_write",
    "اسينكور_ديسباتشير_هاندل_اكتب_يفينت": "asyncore.dispatcher.handle_write_event",
    "اسينكور_ديسباتشير_هاندل_اكسيبت": "asyncore.dispatcher.handle_accept",
    "اسينكور_ديسباتشير_هاندل_اكسيبتيد": "asyncore.dispatcher.handle_accepted",
    "اسينكور_ديسباتشير_هاندل_خطأ": "asyncore.dispatcher.handle_error",
    "اسينكور_ديسباتشير_هاندل_كونيكت": "asyncore.dispatcher.handle_connect",
    "اسينكور_ديسباتشير_هاندل_كونيكت_يفينت": "asyncore.dispatcher.handle_connect_event",
    "اسينكور_ديسباتشير_هاندل_يكسبت": "asyncore.dispatcher.handle_expt",
    "اسينكور_ديسباتشير_هاندل_يكسبت_يفينت": "asyncore.dispatcher.handle_expt_event",
    "اسينكور_ديسباتشير_وريتابل": "asyncore.dispatcher.writable",
    "اسينكور_ديسباتشير_ويث_سيند": "asyncore.dispatcher_with_send",
    "اسينكور_ديسباتشير_ويث_سيند_سيند": "asyncore.dispatcher_with_send.send",
    "اسينكور_ديسباتشير_ويث_سيند_هاندل_اكتب": "asyncore.dispatcher_with_send.handle_write",
    "اسينكور_ديسباتشير_ويث_سيند_وريتابل": "asyncore.dispatcher_with_send.writable",
    "اسينكور_ديسباتشير_ويث_سيند_ينيتيات_سيند": "asyncore.dispatcher_with_send.initiate_send",
    "اسينكور_ريدوريت": "asyncore.readwrite",
    "اسينكور_كومباكت_تراسيباك": "asyncore.compact_traceback",
    "اسينكور_لوب": "asyncore.loop",
    "اسينكور_ملف_ديسباتشير": "asyncore.file_dispatcher",
    "اسينكور_ملف_ديسباتشير_ضبط_ملف": "asyncore.file_dispatcher.set_file",
    "اسينكور_ملف_غلاف": "asyncore.file_wrapper",
    "اسينكور_ملف_غلاف_أغلق": "asyncore.file_wrapper.close",
    "اسينكور_ملف_غلاف_اقرأ": "asyncore.file_wrapper.read",
    "اسينكور_ملف_غلاف_اكتب": "asyncore.file_wrapper.write",
    "اسينكور_ملف_غلاف_جيتسوكوبت": "asyncore.file_wrapper.getsockopt",
    "اسينكور_ملف_غلاف_ريكف": "asyncore.file_wrapper.recv",
    "اسينكور_ملف_غلاف_سيند": "asyncore.file_wrapper.send",
    "اسينكور_ملف_غلاف_فيلينو": "asyncore.file_wrapper.fileno",
    "اسينكور_يكسيت_نو": "asyncore.ExitNow",
}

PYASYNCORE_CONSTS = {
    "اسينكور_EBADF": "asyncore.EBADF",
    "اسينكور_EPIPE": "asyncore.EPIPE",
    "اسينكور_يجين": "asyncore.EAGAIN",
    "اسينكور_يسكون": "asyncore.EISCONN",
    "اسينكور_يشوتدون": "asyncore.ESHUTDOWN",
    "اسينكور_يكونابورتيد": "asyncore.ECONNABORTED",
    "اسينكور_يكونريسيت": "asyncore.ECONNRESET",
    "اسينكور_يلريدي": "asyncore.EALREADY",
    "اسينكور_ينبروجريس": "asyncore.EINPROGRESS",
    "اسينكور_ينفال": "asyncore.EINVAL",
    "اسينكور_ينوتكون": "asyncore.ENOTCONN",
    "اسينكور_يواولدبلوك": "asyncore.EWOULDBLOCK",
}

IMPORT_MODULES = ['asyncore']
IMPORT_CHECK = r"(?<![\w.])(?:asyncore)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYASYNCORE_HELP = [
    "# pyasyncore - مكتبة asyncore للغة APL",
]

_PYASYNCORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyasyncore_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYASYNCORE_CONSTS:
        return PYASYNCORE_CONSTS[word]
    if word in PYASYNCORE_FUNCS:
        return PYASYNCORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYASYNCORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYASYNCORE_TOKEN.sub(_pyasyncore_replace, text)
