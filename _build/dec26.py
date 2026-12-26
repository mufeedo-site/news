# 26 Dec 2026 batch: gold rebounds before year-end (AR), US warship off Cuba (AR), truce ends and strikes resume (EN)
import json, os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'articles.json')
arts=json.load(open(P,encoding='utf-8'))
PUB='2026-12-26T08:45:00+02:00'
def art(**kw):
    a=dict(date_iso='2026-12-26',pub_iso=PUB,mod_iso=PUB,twin=None,rank=0)
    a.update(kw); return a

gold=art(
 slug='gold-dollar-dec26',lang='ar',cat='أسعار الذهب',
 title='الذهب يرتد 20 جنيهًا إلى 5640 قبل ختام العام والأونصة تثبت عند 3637 دولارًا',
 desc='ارتفع سعر الذهب في مصر 20 جنيهًا صباح السبت 26 ديسمبر 2026 ليصل عيار 21 إلى 5640 جنيهًا للبيع، بعد أسبوع خسر فيه 160 جنيهًا، بينما استقرت الأونصة العالمية عند نحو 3637 دولارًا والدولار عند 53.88 جنيهًا.',
 date_display='26 ديسمبر 2026',
 paras=[
  'ارتفع سعر الذهب في مصر 20 جنيهًا في الجرام صباح السبت 26 ديسمبر 2026، ليصل عيار 21 إلى 5640 جنيهًا للبيع و5600 جنيهات للشراء، بحسب جدول «مصراوي» المحدَّث في السابعة و40 دقيقة، في ارتداد محدود بعد أسبوع خسر فيه المعدن 160 جنيهًا.',
  'وسجل عيار 24 نحو 6445 جنيهًا للبيع و6400 جنيهات للشراء بزيادة 20 جنيهًا، وعيار 18 نحو 4835 جنيهًا للبيع و4800 جنيهات للشراء بزيادة 20 جنيهًا، وعيار 14 نحو 3760 جنيهًا للبيع و3735 جنيهًا للشراء بزيادة 15 جنيهًا، وعيار 10 نحو 2685 جنيهًا للبيع و2665 جنيهًا للشراء. وارتفع الجنيه الذهب 160 جنيهًا إلى 45,120 جنيهًا للبيع و44,800 جنيهًا للشراء.',
  'وسجلت الأونصة داخل السوق المحلي 200,485 جنيهًا للبيع و199,060 جنيهًا للشراء بزيادة 710 جنيهات، وهي حركة أكبر من حركة الجرام لأن الأونصة 31.1 جرام، ولأن سعر الصرف يدخل في تسعيرها.',
  'والأرقام المنشورة اليوم في المواقع المصرية تختلف مرة أخرى، والفارق ليس خطأ بالضرورة: «مصراوي» ينشر 5640 جنيهًا للبيع، و«المصري اليوم» ينشر 5635 جنيهًا في تحديث منتصف النهار، و«اليوم السابع» ينشر 5615 جنيهًا ويقول إن السعر استقر عند مستوى ختام الجمعة بعد ارتفاع 10 جنيهات. الفرق بين 5615 و5640 هو 25 جنيهًا، وهو فرق توقيت تحديث وسعر بيع مقابل سعر شراء، لا فرق في سوقين مختلفين. القاعدة العملية: ثبّت مصدرًا واحدًا وقارن به.',
  'عالميًا، استقرت الأونصة عند نحو 3637 دولارًا صباح السبت، بحسب «مصر نيوز» في السابعة و6 دقائق، وهو نفس المستوى الذي سجله «روي نيوز» عند 3636.99 دولارًا. وعلى أساس أسبوعي، أنهى المعدن الأسبوع منخفضًا 0.59% عند 3636.39 دولارًا، بحسب تقرير «ميتال إيه بي آي» الأسبوعي، بعد أن لامس أدنى مستوى له في أسبوعين خلال منتصف الأسبوع.',
  'وهذا يعني أن الارتداد المحلي اليوم لم يأتِ من صعود عالمي، فالمعدن شبه ثابت. جاء من عاملين محليين: هدوء سعر الصرف بعد أسبوع من قوة الجنيه، ورفع التجار هامشهم قليلًا بعد أن ضغطوه إلى نحو 2% أمس. السوق المحلي يتحرك بالطلب وهامش التحوط بقدر ما يتحرك بالسعر العالمي.',
  'وفي سوق الصرف، سجل الدولار 53.88 جنيهًا كمتوسط للسعر الرسمي صباح السبت، بتراجع طفيف قدره قرش واحد، بحسب «صدى البلد» في السابعة و55 دقيقة. والمسار الأسبوعي: 54.03 جنيهًا يوم 20 ديسمبر، ثم 53.87 يوم 21، و53.77 يوم 22، و53.85 يوم 23، و53.83 يوم 24، ثم 53.88 يومي 25 و26. أي أن الجنيه ربح نحو 15 قرشًا في أسبوع، والبنوك مغلقة اليوم السبت.',
  'وبحساب السعر النظري للجرام عيار 21 من الأونصة العالمية وسعر الصرف: 3637 × 53.88 ÷ 31.1035 × 0.875 = نحو 5513 جنيهًا، أي أن السوق عند 5640 يتداول أعلى من السعر النظري بنحو 127 جنيهًا، أو 2.3%. والحساب تقديري ومن إعدادنا وليس سعرًا رسميًا، ويعتمد على معامل نقاء 0.875 للعيار 21.',
  'وعلى مستوى الشهر، العيار 21 كان 5800 جنيه يوم 20 ديسمبر و5640 اليوم، أي خسارة 160 جنيهًا في ستة أيام، وهي أكبر هبوط أسبوعي في ديسمبر. لكن منذ بداية الشهر الأسعار ما زالت أعلى من مستويات أوائل ديسمبر، لأن الهبوط جاء بعد موجة صعود قوية في النصف الأول من الشهر.',
  'ولمن يفكر في الشراء قبل نهاية العام، الصورة الحالية: العلاوة المحلية 2.3% وهي أقل من 4.2% التي كانت قبل أسبوع، والمعدن العالمي قرب أدنى مستوى في أسبوعين، والدولار شبه مستقر. هذا يجعل الشراء اليوم أرخص نسبيًا من الأسبوع الماضي، لكنه لا يحمي من هبوط جديد لو جاءت بيانات أميركية أقوى من المتوقع في يناير ورفعت احتمالات زيادة الفائدة.',
  'وما يستحق المتابعة في الأسبوع الأخير من 2026: توقعات البنوك للعام الجديد، إذ يتوقع «مورجان ستانلي» وصول الأونصة إلى 5250 دولارًا و«يو بي إس» إلى 5000 دولار، ويرى مجلس الذهب العالمي أن احتمالات الصعود تفوق مخاطر الهبوط مع إمكانية زيادة 10% إلى 20% في السيناريو الصاعد، بحسب «المصري اليوم». هذه توقعات لا نضمنها، لكنها تفسر لماذا لا يزال الطلب المحلي على السبائك مرتفعًا رغم هبوط ديسمبر.',
 ],
 sources=[('مصراوي (أسعار الذهب)','https://www.masrawy.com/gold'),
          ('صدى البلد (سعر الدولار)','https://elbaladtv.net/currency'),
          ('اليوم السابع (أسعار الصاغة)','https://www.youm7.com/story/2026/12/26/%D8%A3%D8%B3%D8%B9%D8%A7%D8%B1-%D8%A7%D9%84%D8%B0%D9%87%D8%A8-%D8%A7%D9%84%D9%8A%D9%88%D9%85-%D8%A7%D9%84%D8%B3%D8%A8%D8%AA-26-%D8%AF%D9%8A%D8%B3%D9%85%D8%A8%D8%B1-2026-%D9%81%D9%8A-%D9%85%D8%B5%D8%B1-%D8%B9%D9%8A%D8%A7%D8%B1/7668609'),
          ('مصر نيوز (الأونصة عالميًا)','https://misrnews.com/2026/12/26/home/d00201a98dc88bb30cb49761dc6b079b'),
          ('MetalAPI (الأداء الأسبوعي)','https://metalapi.com/ar/news/metals-weekly-recap-2026-week-52'),
          ('المصري اليوم (توقعات 2027)','https://www.almasryalyoum.com/news/details/4447884')])

cuba=art(
 slug='cuba-us-dec26',lang='ar',cat='عالمي',
 title='سفينة حربية أميركية قبالة كوبا وتحويل رحلات فلوريدا بسبب «عمليات خاصة»',
 desc='رُصدت سفينة حربية أميركية قبالة الساحل الكوبي في يوم عيد الميلاد، وحوّلت إدارة الطيران الفيدرالية رحلات دولية متجهة إلى فلوريدا بسبب «عمليات خاصة»، بينما يقول ترامب إن إدارته ستقرر خلال أسابيع ما إذا كان التدخل العسكري في كوبا «ضروريًا».',
 date_display='26 ديسمبر 2026',
 paras=[
  'رُصدت سفينة حربية أميركية قبالة الساحل الكوبي يومي 24 و25 ديسمبر 2026، في وقت تحوّل فيه إدارة الطيران الفيدرالية الأميركية رحلات دولية متجهة إلى جنوب فلوريدا بسبب ما وصفته بـ«عمليات خاصة»، في مؤشرين متزامنين على تصعيد عسكري محتمل تجاه هافانا.',
  'السفينة هي «يو إس إس هيرشل وودي ويليامز»، وهي قاعدة بحرية متنقلة من نوع «إكسبيديشنري سي بيز» وليست حاملة طائرات كما وصفها بعض التقارير، وتظهر في فيديو صوّره مسافرو سفينة سياحية قبالة الطرف الشرقي لكوبا. وقالت وكالة «رويترز» إنها تحققت من هوية السفينة عبر بيانات التتبع، وإنها كانت تحمل أربع مروحيات هجومية من طراز إم إتش-60 على الأقل.',
  'وقال مسؤول في القيادة الجنوبية الأميركية لشبكة «إيه بي سي» إن القيادة «تنفذ سلسلة تدريبات بحرية وبرمائية في الكاريبي، بما في ذلك في محيط قاعدة جوانتانامو البحرية». وأضاف متحدث أن قوات أميركية ستتوجه قريبًا إلى القاعدة في تدريبات مماثلة، وأن العمليات البرمائية تعني قدرة على الإنزال من البحر إلى البر.',
  'ووفق مسؤولين أميركيين اثنين، عقد كبار مسؤولي البنتاغون اجتماعًا الأسبوع الماضي لمراجعة وتحديث الخطط المتعلقة بعملية عسكرية محتملة في كوبا. وقالت وزارة الدفاع في بيان إن «تحريك القوات الأميركية دعمًا للتدريبات والمناورات في أنحاء العالم جزء روتيني من الحفاظ على الجاهزية»، وإنها لا تتحدث عن عمليات مستقبلية افتراضية.',
  'وفي الجو، أصدرت إدارة الطيران الفيدرالية إشعارًا يحوّل مسار الرحلات الدولية القادمة إلى منطقة ميامي «بسبب عمليات خاصة»، ومددته حتى التاسعة مساء السبت بتوقيت فلوريدا بعد أن كان مقررًا أن ينتهي مساء الجمعة، ويشمل مطارات منها ميامي الدولي وقاعدة هومستيد الجوية. وهناك إشعار ثانٍ يحوّل رحلات من أجزاء من الولايات المتحدة وكندا إلى مطاري فورت لودرديل هوليوود وأوبا لوكا التنفيذي.',
  'ولم تربط الإدارة الإشعارات بكوبا رسميًا. ولاحظ محللون في المصادر المفتوحة أن المسار ليس جديدًا وأن الإشعارات تُجدد منذ 17 ديسمبر على الأقل، أي بالتوازي مع إقامة ترامب في مار-أ-لاجو، وأنها لا تذكر كوبا بأي شكل. وهذا يعني أن الإشعار وحده ليس دليلًا على عملية وشيكة، لكنه يصبح ذا معنى مع تحركات السفينة.',
  'وقال ترامب لشبكة «إن بي سي» الخميس إن إدارته لم تحسم الأمر بعد: «لا نعرف، لكن خلال أسبوعين أو ثلاثة سنحدد المسألة». وكان قد هدد علنًا بعمل عسكري في كوبا منذ أشهر، وفرض حصارًا بحريًا واقتصاديًا على الجزيرة خلال جزء كبير من العام، وهو ما فاقم أزمة شبكة الكهرباء ونقص الغذاء والمياه.',
  'والملف ليس عسكريًا فقط. فالنائب الجمهوري بيل كاسيدي قال في منصة إكس: «هجوم استباقي على كوبا يجب أن يوافق عليه الكونجرس ما لم يكن هناك تهديد وشيك للولايات المتحدة. لم يُبذل أي جهد لإثبات أن كوبا تمثل خطرًا أمنيًا كبيرًا». وقالت النائبة الديمقراطية براميلا جايابال: «كوبا لا تمثل تهديدًا وشيكًا. العمل العسكري دون موافقة الكونجرس غير دستوري».',
  'ويرى خبراء أن توقيت أي عملية قد يكون قبل الثالث من يناير، حين يعود الديمقراطيون إلى الأغلبية في الكونجرس، وهو أيضًا التاريخ الذي يوافق مرور عام على إنزال قوات خاصة أميركية في كاراكاس لاعتقال الرئيس الفنزويلي نيكولاس مادورو، بحسب «ذا هيل». أي أن نافذة القرار قد تكون أضيق مما تبدو.',
  'ودوليًا، طلبت الصين من الولايات المتحدة الجمعة «التوقف فورًا عن التهديد باستخدام القوة» ضد كوبا وإنهاء الحصار وكل أشكال العقوبات، وقالت إنها تعارض التهديد أو استخدام القوة في العلاقات الدولية. وفي الأسبوع نفسه، قررت ترينيداد وتوباغو خفض علاقاتها الدبلوماسية مع كوبا، وهو ما وصفتها هافانا بأنه «استسلام للولايات المتحدة» وقطع غير مبرر للعلاقات.',
  'ولماذا يهم هذا خارج المنطقة؟ لأن أي عمل عسكري أميركي في الكاريبي سيعيد رسم أولويات واشنطن العسكرية في وقت توجد فيه قواتها في حالة استنفار في البحر الأحمر والخليج، وسيدفع دول أميركا اللاتينية إلى مواقف حادة، وقد يفتح ملف العقوبات والهجرة من جديد. كما أن أي ضربة دون موافقة الكونجرس ستثير نقاشًا دستوريًا داخليًا في سنة انتخابية.',
  'ما يستحق المتابعة: هل يبقى إشعار الطيران بعد مساء السبت أم يُمدد، وما إذا كانت السفينة الثانية أو قوات الإنزال ستصل إلى جوانتانامو، وهل يصدر الكونجرس أي موقف رسمي قبل يناير، وأي تصريح من ترامب عن «الأسابيع القادمة» يحدد الجدول الزمني.',
 ],
 sources=[('ABC News (هوية السفينة وتدريبات القيادة الجنوبية)','https://abcnews.com/International/us-warship-spotted-headed-cuba/story?id=139182986'),
          ('The Hill (مواقف النواب ونافذة التوقيت)','https://thehill.com/policy/defense/6302499-us-navy-warship-spotted-cuba/'),
          ('Türkiye Today (إشعارات الطيران الفيدرالي)','https://www.turkiyetoday.com/world/faa-reroutes-florida-flights-for-special-operations-as-us-warship-nears-cuba-3235261'),
          ('Anadolu (الموقف الصيني وتصريح ترامب)','https://www.aa.com.tr/en/world/morning-briefing-dec-26-2026/4171471'),
          ('Xinhua (ترينيداد وتوباغو)','http://english.news.cn/20261226/0762c2cb8f7245f7827d08ff28ab12ea/c.html')])

truce=art(
 slug='truce-ends-dec26',lang='en',cat='World',
 title='Russia resumes ballistic strikes on Kyiv hours after Christmas truce expires',
 desc='Russia fired ballistic missiles at Kyiv and drones at other regions early on 26 December 2026, hours after the 48-hour Christmas truce ended, with both sides claiming thousands of violations during the pause.',
 date_display='26 December 2026',
 paras=[
  'Russia resumed ballistic missile and drone attacks on Ukraine early on Saturday 26 December 2026, hours after the 48-hour Christmas truce expired, with explosions reported in Kyiv and an apartment building hit in the capital.',
  'Kyiv mayor Vitali Klitschko said on Telegram that the capital was under ballistic attack and that an infrastructure facility had been hit, causing water outages along the Dnieper. The city administration later reported that a five-storey apartment building had been struck and that 11 people were injured. The Ukrainian Air Force said long-range drones were also targeting Zaporizhzhia and Donetsk region.',
  'The truce ended at 23:01 Kyiv time on Friday. Both sides said major long-range strikes had stopped during the pause, and the US European Command said that "after nearly five years of war there have been no major long range strikes reported by either side since the ceasefire began" - the most concrete result of the arrangement.',
  'The quiet did not extend to the front line. Russia\'s defence ministry said it had recorded 3,556 violations by Ukrainian forces since the truce began, including 3,360 drone strikes and 189 cases of shelling or other weapons fire, and said Russian troops had given an "adequate response". Ukraine\'s General Staff put the number far higher, at 7,383 violations: 6,213 drone strikes, 1,041 shelling attacks and 129 assault operations, with one civilian killed and 12 injured.',
  'The two sets of figures cannot be reconciled from open sources, and neither side published evidence that would allow independent verification. What both agree on is that the violations were concentrated along the line of contact, in Donetsk, Zaporizhzhia, Dnipropetrovsk, Sumy, Kharkiv, Luhansk and Kherson regions, rather than in deep strikes on cities.',
  'Even during the truce, Russian attacks killed two people and wounded between eight and 14 others on Friday, depending on the source, according to Ukrainian authorities. The pause followed one of the heaviest barrages of recent months, in which missile and drone attacks on 23 December killed at least 17 people, damaged the Kyiv offices of the International Committee of the Red Cross and forced the closure of a key bridge in the capital.',
  'The Kremlin rejected Ukrainian and European calls to extend the truce across the holiday period. Asked about the proposal, Vladimir Putin said Russia had received no "other requests". Kremlin spokesman Dmitry Peskov said the truce had worked and that Moscow hoped the later pauses would hold.',
  'Two more 48-hour windows remain: one over New Year, from 31 December, and one over Orthodox Christmas on 6-7 January. Both were agreed in the same US-brokered package that produced this week\'s truce, and both carry the same limits - no commitment beyond the window, no political agreement behind them.',
  'The truce also coincided with a fresh NATO-related flashpoint. Finland\'s air force shot down what was very likely a Russian cruise missile carrying explosives near the central town of Pyhajarvi on 23 December, and Helsinki summoned the Russian ambassador over what it called a "serious and exceptional" airspace violation. President Alexander Stubb said there was no reason to believe it was a deliberate attack on Finland, and further suspected violations were reported in the following days.',
  'There has been no progress in US-led talks toward a permanent end to the war. Putin has hardened his territorial and political demands, and the holiday truces remain among the few concrete achievements of the process so far, alongside prisoner exchanges.',
  'What to watch: whether the strikes that resumed on Saturday stay limited to a single night or mark a return to the heavier campaign of early December, whether the New Year window is honoured, and whether the prisoner exchange both sides have signalled takes place. The gap between the two sides\' violation counts also matters: each will use its own number to argue the other broke the truce first when the next window is negotiated.',
 ],
 sources=[('CNN','https://edition.cnn.com/2026/12/25/europe/russia-ukraine-attacks-ceasefire-ends-intl-hnk'),
          ('Ukrinform (Ukraine General Staff count)','https://www.ukrinform.net/rubric-ato/4199027-russia-breaches-48hour-ceasefire-more-than-7300-times-ukraines-general-staff-says.html'),
          ('The Guardian','https://www.theguardian.com/world/2026/dec/25/russian-attacks-ukraine-christmas-truce-violations'),
          ('RFE/RL (Finland airspace violation)','https://www.rferl.org/a/russia-ukraine-ceasefire-finland-airspace-violation-nato/33927967.html'),
          ('Xinhua (Russian defence ministry count)','http://english.news.cn/20261226/0762c2cb8f7245f7827d08ff28ab12ea/c.html')])

for a in (gold,cuba,truce):
    arts=[x for x in arts if x['slug']!=a['slug']]
arts=[gold,cuba]+[a for a in arts if a['lang']=='ar']+[truce]+[a for a in arts if a['lang']=='en']
for lang in ('ar','en'):
    for i,a in enumerate([x for x in arts if x['lang']==lang]): a['rank']=i
json.dump(arts,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('total',len(arts))
