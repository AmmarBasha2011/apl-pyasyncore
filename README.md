Last updated: 2026-12-04

# مكتبة pyasyncore للغة APL

مكتبة asyncore للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `asyncore`.

## التثبيت

```
عمار مكتبة تحميل pyasyncore
```

أو من داخل مشروعك:

```apl
استورد asyncore
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `asyncore`، فلازم تكون متسطبة:

```
pip install pyasyncore
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 53، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسينكور_أغلق_كل` | `asyncore.close_all` | دالة |
| `اسينكور_اقرأ` | `asyncore.read` | دالة |
| `اسينكور_اكتب` | `asyncore.write` | دالة |
| `اسينكور_بول` | `asyncore.poll` | دالة |
| `اسينكور_بول_2` | `asyncore.poll2` | دالة |
| `اسينكور_ديسباتشير` | `asyncore.dispatcher` | دالة |
| `اسينكور_ديسباتشير_أضف_تشانيل` | `asyncore.dispatcher.add_channel` | دالة |
| `اسينكور_ديسباتشير_أغلق` | `asyncore.dispatcher.close` | دالة |
| `اسينكور_ديسباتشير_إنشاء_سوكيت` | `asyncore.dispatcher.create_socket` | دالة |
| `اسينكور_ديسباتشير_اكسيبت` | `asyncore.dispatcher.accept` | دالة |
| `اسينكور_ديسباتشير_بيند` | `asyncore.dispatcher.bind` | دالة |
| `اسينكور_ديسباتشير_ديل_تشانيل` | `asyncore.dispatcher.del_channel` | دالة |
| `اسينكور_ديسباتشير_ريدابل` | `asyncore.dispatcher.readable` | دالة |
| `اسينكور_ديسباتشير_ريكف` | `asyncore.dispatcher.recv` | دالة |
| `اسينكور_ديسباتشير_سجل` | `asyncore.dispatcher.log` | دالة |
| `اسينكور_ديسباتشير_سجل_معلومات` | `asyncore.dispatcher.log_info` | دالة |
| `اسينكور_ديسباتشير_سيند` | `asyncore.dispatcher.send` | دالة |
| `اسينكور_ديسباتشير_ضبط_ريوس_ادر` | `asyncore.dispatcher.set_reuse_addr` | دالة |
| `اسينكور_ديسباتشير_ضبط_سوكيت` | `asyncore.dispatcher.set_socket` | دالة |
| `اسينكور_ديسباتشير_كونيكت` | `asyncore.dispatcher.connect` | دالة |
| `اسينكور_ديسباتشير_ليستين` | `asyncore.dispatcher.listen` | دالة |
| `اسينكور_ديسباتشير_هاندل_أغلق` | `asyncore.dispatcher.handle_close` | دالة |
| `اسينكور_ديسباتشير_هاندل_اقرأ` | `asyncore.dispatcher.handle_read` | دالة |
| `اسينكور_ديسباتشير_هاندل_اقرأ_يفينت` | `asyncore.dispatcher.handle_read_event` | دالة |
| `اسينكور_ديسباتشير_هاندل_اكتب` | `asyncore.dispatcher.handle_write` | دالة |
| `اسينكور_ديسباتشير_هاندل_اكتب_يفينت` | `asyncore.dispatcher.handle_write_event` | دالة |
| `اسينكور_ديسباتشير_هاندل_اكسيبت` | `asyncore.dispatcher.handle_accept` | دالة |
| `اسينكور_ديسباتشير_هاندل_اكسيبتيد` | `asyncore.dispatcher.handle_accepted` | دالة |
| `اسينكور_ديسباتشير_هاندل_خطأ` | `asyncore.dispatcher.handle_error` | دالة |
| `اسينكور_ديسباتشير_هاندل_كونيكت` | `asyncore.dispatcher.handle_connect` | دالة |
| `اسينكور_ديسباتشير_هاندل_كونيكت_يفينت` | `asyncore.dispatcher.handle_connect_event` | دالة |
| `اسينكور_ديسباتشير_هاندل_يكسبت` | `asyncore.dispatcher.handle_expt` | دالة |
| `اسينكور_ديسباتشير_هاندل_يكسبت_يفينت` | `asyncore.dispatcher.handle_expt_event` | دالة |
| `اسينكور_ديسباتشير_وريتابل` | `asyncore.dispatcher.writable` | دالة |
| `اسينكور_ديسباتشير_ويث_سيند` | `asyncore.dispatcher_with_send` | دالة |
| `اسينكور_ديسباتشير_ويث_سيند_سيند` | `asyncore.dispatcher_with_send.send` | دالة |
| `اسينكور_ديسباتشير_ويث_سيند_هاندل_اكتب` | `asyncore.dispatcher_with_send.handle_write` | دالة |
| `اسينكور_ديسباتشير_ويث_سيند_وريتابل` | `asyncore.dispatcher_with_send.writable` | دالة |
| `اسينكور_ديسباتشير_ويث_سيند_ينيتيات_سيند` | `asyncore.dispatcher_with_send.initiate_send` | دالة |
| `اسينكور_ريدوريت` | `asyncore.readwrite` | دالة |
| `اسينكور_كومباكت_تراسيباك` | `asyncore.compact_traceback` | دالة |
| `اسينكور_لوب` | `asyncore.loop` | دالة |
| `اسينكور_ملف_ديسباتشير` | `asyncore.file_dispatcher` | دالة |
| `اسينكور_ملف_ديسباتشير_ضبط_ملف` | `asyncore.file_dispatcher.set_file` | دالة |
| `اسينكور_ملف_غلاف` | `asyncore.file_wrapper` | دالة |
| `اسينكور_ملف_غلاف_أغلق` | `asyncore.file_wrapper.close` | دالة |
| `اسينكور_ملف_غلاف_اقرأ` | `asyncore.file_wrapper.read` | دالة |
| `اسينكور_ملف_غلاف_اكتب` | `asyncore.file_wrapper.write` | دالة |
| `اسينكور_ملف_غلاف_جيتسوكوبت` | `asyncore.file_wrapper.getsockopt` | دالة |
| `اسينكور_ملف_غلاف_ريكف` | `asyncore.file_wrapper.recv` | دالة |
| `اسينكور_ملف_غلاف_سيند` | `asyncore.file_wrapper.send` | دالة |
| `اسينكور_ملف_غلاف_فيلينو` | `asyncore.file_wrapper.fileno` | دالة |
| `اسينكور_يكسيت_نو` | `asyncore.ExitNow` | دالة |
| `اسينكور_EBADF` | `asyncore.EBADF` | ثابت |
| `اسينكور_EPIPE` | `asyncore.EPIPE` | ثابت |
| `اسينكور_يجين` | `asyncore.EAGAIN` | ثابت |
| `اسينكور_يسكون` | `asyncore.EISCONN` | ثابت |
| `اسينكور_يشوتدون` | `asyncore.ESHUTDOWN` | ثابت |
| `اسينكور_يكونابورتيد` | `asyncore.ECONNABORTED` | ثابت |
| `اسينكور_يكونريسيت` | `asyncore.ECONNRESET` | ثابت |
| `اسينكور_يلريدي` | `asyncore.EALREADY` | ثابت |
| `اسينكور_ينبروجريس` | `asyncore.EINPROGRESS` | ثابت |
| `اسينكور_ينفال` | `asyncore.EINVAL` | ثابت |
| `اسينكور_ينوتكون` | `asyncore.ENOTCONN` | ثابت |
| `اسينكور_يواولدبلوك` | `asyncore.EWOULDBLOCK` | ثابت |
