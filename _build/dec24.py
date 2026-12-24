# 24 Dec 2026 batch: gold rebound vs local dip (AR), oil/Basra (AR), Christmas ceasefire (EN)
import json, os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'articles.json')
arts=json.load(open(P,encoding='utf-8'))
PUB='2026-12-24T08:50:00+02:00'
def art(**kw):
    a=dict(date_iso='2026-12-24',pub_iso=PUB,mod_iso=PUB,twin=None,rank=0)
    a.update(kw); return a

gold=art(
 slug='gold-dollar-dec24',lang='ar',cat='أسعار الذهب',
 title='الذهب يرتد عالميًا 21 دولارًا لكن العيار 21 يهبط 5 جنيهات إلى 5630 والدولار ثابت عند 53.85',
 desc='ارتد الذهب عالميًا إلى 3647.40 دولارًا للأونصة (+0.60%) صباح الخميس 24 ديسمبر 2026، بينما هبط عيار 21 في مصر 5 جنيهات إلى 5630 جنيهًا للبيع، واستقر الدولار في البنك الأهلي عند 53.85 جنيهًا للشراء و53.95 للبيع، مع تراجع 30 قرشًا في أسبوع.',
 date_display='24 ديسمبر 2026',
 paras=[
  'هبط سعر الذهب في مصر 5 جنيهات في الجرام صباح الخميس 24 ديسمبر 2026، ليصل عيار 21 إلى 5630 جنيهًا للبيع و5600 جنيهات للشراء، بحسب جدول «مصراوي» المحدَّث في السابعة و36 دقيقة، في وقت ارتد فيه المعدن عالميًا صاعدًا نحو 21 دولارًا للأونصة.',
  'وسجل عيار 24 نحو 6435 جنيهًا للبيع و6400 جنيهات للشراء بتراجع 5 جنيهات، وعيار 18 نحو 4825 جنيهًا للبيع و4800 جنيهات للشراء بتراجع 5 جنيهات، وعيار 14 نحو 3755 جنيهًا للبيع و3735 جنيهًا للشراء دون تغيير، وعيار 10 نحو 2680 جنيهًا للبيع و2665 جنيهًا للشراء. وتراجع الجنيه الذهب 40 جنيهًا إلى 45,040 جنيهًا للبيع و44,800 جنيهًا للشراء.',
  'أما سعر الأونصة داخل السوق المحلي فسجل 200,130 جنيهًا للبيع و199,060 جنيهًا للشراء بتراجع 175 جنيهًا، وهي القيمة التي يشتري بها التجار الأونصة من الجمهور ويبيعونها له، وتختلف عن سعر الأونصة العالمي لأنه يدخل فيها سعر الصرف والمصنعية وهامش التاجر.',
  'ولا تشمل الأسعار المصنعية، التي تتراوح بين 100 و150 جنيهًا في الجرام بحسب «المصري اليوم»، وتختلف من تاجر لآخر ومن قطعة لأخرى، وهي ما يفسر الفرق بين سعر الجرام في الجدول والسعر الذي يدفعه المشتري في المحل.',
  'عالميًا، ارتفعت العقود الفورية 21.61 دولارًا بنسبة 0.60% إلى 3647.40 دولارًا للأونصة في تداولات الصباح، بعد تداولات تراوحت بين 3606.67 دولارًا و3648.60 دولارًا، بحسب «المصري اليوم». وقبل ذلك بساعة كان السعر 3638.03 دولارًا بزيادة 0.4% عن إغلاق الأربعاء، بحسب «إيكونومي ميدل إيست»، ما يعني أن السعر تحرك صاعدًا خلال الجلسة الآسيوية.',
  'والارتداد جاء بعد يومين من الهبوط الحاد. وتظهر بيانات «المصري اليوم» أن الذهب منخفض 15.50% منذ بداية العام و18.60% على أساس سنوي، و14.78% في ثلاثة أشهر، بينما ارتفع 2.59% في شهر واحد وهبط 1.32% في أسبوع. و«إيكونومي ميدل إيست» يصف العام بأنه أكبر انخفاض سنوي للمعدن منذ 2013.',
  'المحرك الرئيسي للارتداد هو بيانات التضخم الأميركية: مؤشر أسعار الاستهلاك الشخصي (PCE) ارتفع 3.8% سنويًا في نوفمبر، والأساسي 0.2% شهريًا و3.4% سنويًا، وكلاهما أعلى بكثير من هدف الفيدرالي عند 2%، بحسب بيانات مكتب التحليل الاقتصادي الأميركي. ورفع ذلك احتمالات رفع الفائدة في يناير إلى 85%، وهي نسبة تبدو متناقضة مع صعود الذهب: رفع الفائدة يرفع تكلفة حيازة المعدن الذي لا يدر عائدًا، لكن جزءًا من الصعود هو شراء على الانخفاض بعد هبوط الأسبوع.',
  'وفي سوق الصرف، سجل البنك المركزي المصري الدولار عند 53.8472 جنيه للشراء و53.9863 جنيه للبيع، بحسب «مستقبل وطن نيوز» في السادسة و3 دقائق صباحًا. وفي البنك الأهلي المصري، استقر الدولار عند 53.85 جنيهًا للشراء و53.95 جنيهًا للبيع دون تغيير عن الأربعاء، بحسب «صدى البلد» في السابعة و55 دقيقة.',
  'ويعطي جدول آخر سبعة أيام صورة أوضح لحركة الجنيه: 54.10 جنيهًا يومي 18 و19 ديسمبر، ثم 54.03 يوم 20، و53.87 يوم 21، و53.77 يوم 22، ثم 53.85 يومي 23 و24، أي أن الجنيه قوي 25 قرشًا خلال الأسبوع ثم ارتد قرشين. وبحساب البنك المركزي، تراجع الدولار نحو 30 قرشًا في سعري الشراء والبيع مقارنة بـ16 ديسمبر، من 54.14 و54.28 إلى 53.84 و53.98، بحسب «المصري اليوم».',
  'وهنا يظهر الفرق بين السوقين: لو حسبنا السعر النظري للجرام عيار 21 من سعر الأونصة العالمي وسعر الصرف، فسيكون 3647.40 × 53.9863 ÷ 31.1035 × 0.875 = نحو 5539 جنيهًا، أي أن السوق يتداول أعلى منه بنحو 91 جنيهًا، أو 1.6%. والحساب تقديري ومن إعدادنا وليس سعرًا رسميًا، ويعتمد على معامل نقاء 0.875 لعيار 21.',
  'والمقارنة مع أمس مفيدة: أمس كان السعر النظري نحو 5450 جنيهًا والسوق 5635، أي علاوة 185 جنيهًا (3.4%). اليوم ارتفع المعدن عالميًا وارتفع السعر النظري نحو 90 جنيهًا، لكن السوق هبط 5 جنيهات، فانضغطت العلاوة إلى النصف تقريبًا. التفسير الأقرب أن السوق المحلي كان قد تسعّر أمس بهبوط أسرع من المعدن، ويصحح اليوم مع الارتداد العالمي بدل أن يلحقه.',
  'وللمشتري، الخلاصة العملية أن الذهب في مصر يتحرك بثلاثة عوامل في وقت واحد: سعر الأونصة، وسعر الدولار، وطلب السوق المحلي. اليوم تحرك العاملان الأولان في اتجاهين متعاكسين جزئيًا، فبقي السعر شبه ثابت. ولو استمر المعدن فوق 3640 دولارًا وتراجع الدولار من جديد، فالسعر النظري سيرتفع ويصبح من الصعب أن يبقى السوق عند 5630.',
 ],
 sources=[('مصراوي (أسعار الذهب)','https://www.masrawy.com/gold'),
          ('صدى البلد (سعر الدولار)','https://elbaladtv.net/currency'),
          ('المصري اليوم (الذهب عالميًا ومحليًا)','https://www.almasryalyoum.com/news/details/4447010'),
          ('مستقبل وطن (أسعار البنك المركزي)','https://www.mwatan.news/1048739'),
          ('Economy Middle East (بيانات PCE وتوقعات الفائدة)','https://economymiddleeast.com/news/gold-prices-rise-0-4-percent-to-3638-03-but-head-for-weekly-loss-as-january-fed-rate-hike-odds-hit-85-percent/')])

oil=art(
 slug='oil-basra-dec24',lang='ar',cat='اقتصاد',
 title='برنت يتراجع إلى 90.34 دولارًا رغم هجمات على منشآت سعودية وثلاث ناقلات قرب البصرة',
 desc='تراجع خام برنت 0.3% إلى 90.34 دولارًا وغرب تكساس إلى 81.32 دولارًا بعد أن استبعد ترامب عملًا عسكريًا فوريًا ضد إيران، رغم إعلان الحوثيين مهاجمة منشآت في جازان والرياض وينبع، وتعرض ثلاث ناقلات لهجمات قرب ميناء البصرة أوقفت صادرات العراق.',
 date_display='24 ديسمبر 2026',
 paras=[
  'تراجعت أسعار النفط صباح الخميس 24 ديسمبر 2026 رغم يوم من الهجمات على منشآت طاقة في السعودية وناقلات قرب ميناء البصرة العراقي، لأن السوق قرأ تصريحات الرئيس الأميركي دونالد ترامب عن إيران كإشارة إلى أن المواجهة العسكرية المباشرة ليست قريبة.',
  'وهبط خام برنت 31 سنتًا، أو 0.3%، إلى 90.34 دولارًا للبرميل، بينما ارتفع غرب تكساس الوسيط 0.1% إلى 81.32 دولارًا، بحسب «إيكونوميك تايمز». وكان الخامان قد فقدا أكثر من 3% في جلسة الأربعاء، وهو ما يفسر حجم التراجع في يومين رغم الأخبار الأمنية.',
  'وقال ترامب إن واشنطن ليس لديها «خطة فورية على الإطلاق» لعمل عسكري جديد ضد إيران، بعد لقائه رئيس الوزراء الإسرائيلي غادي أيزنكوت في مار-أ-لاجو، ووصف إيران بأنها ضعيفة عسكريًا واقتصاديًا بسبب التضخم ونقص الوقود. لكنه عاد في تصريح آخر وقال: «آمل أن يتصرفوا بشكل صحيح. وإلا سننهي الأمر»، بحسب «الأناضول»، وهي لغة تبقي الخيار العسكري على الطاولة.',
  'في المقابل، أعلن الحوثيون في اليمن مهاجمة ميناء جازان جنوب غرب السعودية، ومعمل عثمانية للغاز في شرق المملكة، ومنشآت تابعة لأرامكو في الرياض، بحسب «إيكونوميك تايمز». وأفادت «تايمز أوف إنديا» بأن الجماعة تحدثت عن محطة كهرباء في الرياض وبرج تقطير في مصفاة ينبع ومصفاة في الرياض. ولم يصدر رد سعودي على هذه الإعلانات، وهي ادعاءات لم يتم التحقق منها من مصدر مستقل.',
  'وقبل ذلك بقليل، قال التحالف بقيادة السعودية إن دفاعاته الجوية اعترضت ودمرت صاروخًا باليستيًا أطلقه الحوثيون باتجاه شرق السعودية، وإن شظايا الاعتراض سقطت دون إصابات، بحسب المتحدث باسم التحالف تركي المالكي. وكانت منصة الإنذار المبكر السعودية قد أصدرت تنبيهًا في المنطقة الشرقية.',
  'أما الضربة الأكبر للسوق فجاءت من العراق. تعرضت ثلاث ناقلات نفط لهجمات بطائرات مسيّرة قرب ميناء البصرة يوم الأربعاء، وقال مسؤول أمني لـ«الجزيرة» إن العراق لم يتمكن من تصدير النفط بسبب تصاعد الهجمات. وبحسب بيانات أمنية عراقية، استُهدفت «فلوريا» في الواحدة و45 دقيقة، و«إم تي وايلد بيست» في الثالثة، و«ستيلا» في الرابعة و50 دقيقة بطائرتين مسيرتين جنوب غرب الميناء.',
  'ولم تكن هذه المرة الأولى: تعرضت ناقلتان على الأقل لهجمات الثلاثاء، منهما «أوفيلا 1» التي ترفع علم بنما و«إم تي ترايدنت 9»، وثلاث ناقلات في 15 و16 ديسمبر، وناقلة ترفع علم جزر مارشال يوم الأحد. والتصعيد في الممر المائي الضيق جاء بعد مقتل أفراد من الحرس الثوري الإيراني في العراق يوم الاثنين، وهو ما حمّلت طهران واشنطن مسؤوليته.',
  'وشكّل رئيس الوزراء العراقي علي الزيدي لجنتين: الأولى برئاسة هادي العامري، أمين عام منظمة بدر، ستزور إيران لتحديد «الأسباب والدوافع» وراء الهجمات، والثانية برئاسة مستشار الأمن القومي قاسم العبودي للتحقيق في ملابسات الهجمات وتقييم تداعياتها، وأعطاها 24 ساعة لتقديم نتائجها. وقال مجلس محافظة البصرة إن لجنة التحقيق أثبتت أن الهجمات لم تنطلق من داخل الأراضي العراقية، وهو ما لم يؤكده طرف مستقل.',
  'ويرى محللون أن سقف السعر ما زال مفتوحًا. قال برايان مارتن ودانيال هاينز من «إيه إن زد» إن برنت قد يتجاوز 100 دولار حتى دون تصعيد جديد في الشرق الأوسط، لكن تجاوز هذا المستوى لفترة طويلة يحتاج قيودًا فعلية على الإمدادات. ورفع «جولدمان ساكس» توقعه لبرنت في ديسمبر إلى 105 دولارات من 90، ولغرب تكساس إلى 94 من 81، وتحدث عن سيناريو 140 دولارًا في 2027 إذا بقي إنتاج الخليج أقل بنحو 3.5 مليون برميل يوميًا من متوسط 2025.',
  'وبالنسبة لمصر، السعر عند 90 دولارًا لا يزال مرتفعًا عن المستويات التي بُني عليها كثير من التوقعات قبل التصعيد، وكل ارتفاع في برنت يرفع فاتورة استيراد المنتجات البترولية بالدولار، وهو ما يضغط على الميزان التجاري ويقابله جزئيًا قوة الجنيه التي خفضت تكلفة الدولار 30 قرشًا في أسبوع.',
  'وعلى مستوى الملاحة، استمرار الهجمات على الناقلات في الخليج والبحر الأحمر يعني ارتفاع أقساط التأمين على الشحن، وهو ما قد يدفع بعض الخطوط إلى تحويل مسارها حول رأس الرجاء الصالح، فيؤثر على إيرادات قناة السويس ويزيد زمن الرحلة وتكلفتها.',
  'ما يستحق المتابعة في الأيام القادمة: هل يتوقف استهداف الناقلات قرب البصرة وتستأنف الصادرات العراقية، وماذا تسفر عنه لجنة العبودي، وهل يرد التحالف على إعلانات الحوثيين الأخيرة. أي واحد من هذه الملفات الثلاثة قد يعيد برنت فوق 93 دولارًا التي لامسها أمس.',
 ],
 sources=[('The Economic Times (أسعار النفط وتصريحات ترامب)','https://economictimes.indiatimes.com/markets/commodities/news/oil-price-today-december-24-brent-crude-dips-to-90-as-trumps-latest-comments-ease-fears-heres-what-he-said/articleshow/137000806.cms'),
          ('Al Jazeera (هجمات الناقلات قرب البصرة)','https://www.aljazeera.com/news/2026/12/23/drone-attacks-target-three-oil-tankers-near-basra-iraq-halts-oil-exports'),
          ('Anadolu (اعتراض الصاروخ وتصريحات ترامب عن إيران)','https://www.aa.com.tr/en/world/morning-briefing-dec-24-2026/4169327'),
          ('Times of India (إعلانات الحوثيين)','https://timesofindia.indiatimes.com/india/india-international-breaking-news-today-december-24/liveblog/136994255.cms')])

cease=art(
 slug='ceasefire-dec24',lang='en',cat='World',
 title='Russia and Ukraine begin 48-hour Christmas ceasefire after a day of strikes that killed at least 16',
 desc='A US-brokered 48-hour Christmas ceasefire came into force at 21:01 GMT on 23 December 2026 after Russian missile and drone attacks killed at least 16 people across Ukraine, with both sides vowing to respond to any violations.',
 date_display='24 December 2026',
 paras=[
  'A 48-hour Christmas ceasefire between Russia and Ukraine came into force at 21:01 GMT on Wednesday 23 December 2026, hours after a day of Russian missile and drone attacks that killed at least 16 people across Ukraine and damaged the Kyiv offices of the International Committee of the Red Cross.',
  'Both defence ministries said they would observe the truce, which runs until the end of Friday 25 December, and both said they would respond to any violation. Ukrainian President Volodymyr Zelensky said before it began that his country was "ready to do everything necessary" to secure the silence, while Russia\'s defence ministry promised an "appropriate response" to any breach.',
  'The pause is the first of three 48-hour truces brokered by the United States after President Donald Trump held separate calls with Zelensky and Vladimir Putin on 11 December. Russia\'s defence ministry said the next windows would run from 31 December to 2 January and from 6 to 8 January, over the New Year and Orthodox Christmas; Al Jazeera reported the third as 5 to 7 January. Reports differ on the exact dates of the final window.',
  'The run-up was one of the heaviest bombardment days in weeks. Russia fired more than 80 missiles and about 200 drones from late on Tuesday and through Wednesday, according to figures cited by the BBC from AFP. Al Jazeera put the death toll at "at least 20", while the BBC reported at least 16; casualty counts from Ukrainian authorities often rise as debris is cleared, and the two figures had not been reconciled at the time of writing.',
  'In Zaporizhzhia, nine people were killed in 24 hours, including a 34-year-old woman and her two daughters, aged 11 and 13, local authorities said. The city near the front line has been under intense attack for weeks. Six people were killed in Kyiv, including at least four in the Podilskyi district in the hours before the truce began.',
  'Ukraine\'s foreign minister said a Russian strike hit and set fire to the ICRC delegation\'s offices in Kyiv. The organisation said the building was damaged and called for international humanitarian law to be respected, a rare direct hit on a neutral humanitarian mission in the capital.',
  'Russia\'s defence ministry said its air defences had shot down more than 850 Ukrainian drones, a figure that could not be independently verified. Ukraine has stepped up long-range drone attacks on Russian refineries and energy sites in recent months, part of an effort to raise the cost of the war for Moscow.',
  'Trump welcomed the truce in a post on Truth Social: "I expect both sides to fully honor their commitments, and hope that we can build on this progress with the upcoming New Year\'s and Orthodox Christmas Ceasefires and, ultimately, bring this terrible War to an END." The EU\'s top diplomat, Kaja Kallas, said the world "will be watching how Russia respects" the agreement.',
  'For all the relief, there is little sign of a political breakthrough. US-led negotiations have made no progress toward a permanent end to the war, Putin has hardened his territorial and political demands, and Trump\'s relationship with Zelensky has grown strained. In Sumy, about 20 miles from the Russian border, residents described the first quiet hours in months with a mixture of relief and scepticism.',
  'A further prisoner exchange is expected in the coming days, according to the BBC, which would be the most concrete humanitarian gain of the holiday arrangements. Officials on both sides have said the truces are limited to the holiday windows and carry no commitment beyond them.',
  'What to watch: whether the truce holds through Friday night, given that both sides have promised to respond to violations; whether the New Year window is honoured in the same way; and whether the expected prisoner swap goes ahead. A single serious incident in the next 48 hours would test how much either side wants the arrangement to survive into January.',
 ],
 sources=[('BBC News','https://www.bbc.com/news/articles/c9m228j70d4go'),
          ('Al Jazeera','https://www.aljazeera.com/news/2026/12/24/russia-ukraine-begin-christmas-ceasefire-after-a-day-of-deadly-strikes'),
          ('Xinhua (Russian defence ministry on truce windows)','http://english.news.cn/20261224/be89ff48e77f467ca043ad6b104b1e8f/c.html'),
          ('Anadolu Agency','https://aa.com.tr/en/russia-ukraine-war/christmas-ceasefire-between-russia-ukraine-goes-into-effect/4169217')])

for a in (gold,oil,cease):
    arts=[x for x in arts if x['slug']!=a['slug']]
arts=[gold,oil]+[a for a in arts if a['lang']=='ar']+[cease]+[a for a in arts if a['lang']=='en']
for lang in ('ar','en'):
    for i,a in enumerate([x for x in arts if x['lang']==lang]): a['rank']=i
json.dump(arts,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('total',len(arts))
