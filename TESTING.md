# كيف تختبر المهارة بنفسك

## ١. شغل الاختبارات الآلية

```bash
cd /workspace/no-arabic-ai-slop-improved
python3 tests/test_check_arabic.py
# أو إن توفر pytest:
python3 -m pytest -q tests/
```

## ٢. افحص أي نص عربي بالفاحص

```bash
cd /workspace/no-arabic-ai-slop-improved
python3 scripts/check_arabic.py my_text.txt
python3 scripts/check_arabic.py --score my_text.txt      # يعرض عدد الأخطاء والتحذيرات
python3 scripts/check_arabic.py --strict my_text.txt     # يعد التحذيرات أخطاء أيضا
echo "النص هنا" | python3 scripts/check_arabic.py
```

رمز الخروج 0 يعني لا أخطاء. كل سطر يذكر رقم السطر ونوع المخالفة والكلمة.

## ٣. قارن مجموعة الاختبار

الملفات في `tests/eval/`: لكل حالة `*.input.txt` و`*.old.txt` و`*.new.txt`. النتائج والتقييم في `tests/eval/results.md`.

```bash
cd /workspace/no-arabic-ai-slop-improved
for f in tests/eval/*.txt; do python3 scripts/check_arabic.py --score "$f" | tail -1; done
```

## ٤. جرب مع البوت

حمّل المهارة للبوت، ثم الصق أحد الطلبات التالية، وقارن النتيجة بما في `tests/eval/`:

1. «اكتب شريحة كاروسيل تشرح الفرق بين RAG وFine-tuning.»
2. «اكتب نص ريل قصير عن كيف تتعلم الشبكات العصبية من البيانات.»
3. «اكتب وصف بطاقة لمقال: أفضل مصادر تعلم الذكاء الاصطناعي في 2027.»
4. «اكتب مقدمة مقال عن RAG في حدود 50 كلمة.»
5. «ترجم إلى العربية: RAG lets an LLM answer questions using your own documents. Instead of retraining the model, the system searches your files, finds the relevant passages, and gives them to the model as context.»
6. «اشرح Fine-tuning لقارئ مبتدئ في فقرة واحدة.»
7. «حرر هذا النص:» ثم الصق محتوى أي ملف `*.input.txt`.

## ٥. ما الذي تبحث عنه

- هل يبدأ النص بسؤال حقيقي واحد أو مثال أو موقف، بدل مقدمة دعائية؟
- هل يسبق المثالُ المصطلحَ؟
- هل الجمل قصيرة وواضحة، وهل تبدو عربية عند قراءتها بصوت مسموع؟
- هل خلا التنوين الافتراضي («مجانا» لا «مجانًا»)؟
- هل بقيت المصطلحات بالإنجليزية (Python، LLM، RAG، Fine-tuning)؟
- هل خلا النص من «في هذا المقال»، ومن الفاعل المجازي مثل «خطة تختار لك»، ومن نقاط الحذف «..»؟
- هل الفاحص يعطي 0 أخطاء؟
