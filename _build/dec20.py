# 20 Dec 2026 batch: gold -10 with steady pound (AR), Chinakuri day 8 / 35 recovered (AR), Hormuz weekly gain (EN)
import json, os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'articles.json')
arts=json.load(open(P,encoding='utf-8'))
PUB='2026-12-20T07:30:00+02:00'
def art(**kw):
    a=dict(date_iso='2026-12-20',pub_iso=PUB,mod_iso=PUB,twin=None,rank=0)
    a.update(kw); return a

gold=art(
 slug='gold-dollar-dec20',lang='ar',cat='أسعار الذهب',
 title='الذهب يهبط 10 جنيهات للعيار 21 إلى 5800 والدولار يثبت عند 54.10 لليوم الرابع',
 desc='هبط سعر الذهب في مصر في تعاملات الأحد 20 ديسمبر 2026 نحو 10 جنيهات، ليصل عيار 21 إلى 5800 جنيه للبيع و5760 جنيهًا للشراء، بحسب جدول «مصراوي»، مع ثبات الدولار عند 54.10 جنيهًا للشراء لليوم الرابع على التوالي.',
 date_display='20 ديسمبر 2026',
 paras=[
  'هبط سعر الذهب في مصر في تعاملات الأحد 20 ديسمبر 2026 نحو 10 جنيهات في الجرام، ليصل عيار 21 إلى 5800 جنيه للبيع و5760 جنيهًا للشراء، بحسب جدول «مصراوي» المحدَّث في السابعة و28 دقيقة صباحًا.',
  'وسجل عيار 24 نحو 6630 جنيهًا للبيع و6585 جنيهًا للشراء بتراجع 10 جنيهات، وعيار 18 نحو 4970 جنيهًا للبيع و4935 جنيهًا للشراء بتراجع 10 جنيهات، وعيار 14 نحو 3865 جنيهًا للبيع و3840 جنيهًا للشراء، وعيار 10 نحو 2765 جنيهًا للبيع و2745 جنيهًا للشراء دون تغيير. وتراجع الجنيه الذهب 80 جنيهًا إلى 46,400 جنيه للبيع و46,080 جنيهًا للشراء.',
  'وفي سوق الصرف، ثبت الدولار في البنك الأهلي المصري عند 54.10 جنيهًا للشراء و54.20 جنيهًا للبيع لليوم الرابع على التوالي، بحسب قناة «صدى البلد». وبهذا يبدأ الجنيه أسبوعه عند نفس مستوى إغلاق الخميس، بعد أن فقد 15 قرشًا خلال الأسبوع الماضي كله.',
  'الهدوء في السعر المحلي يعكس سوقًا تنتظر: البورصات العالمية مغلقة في عطلة نهاية الأسبوع، فآخر سعر مرجعي للأونصة هو إغلاق الجمعة عند 3657.88 دولارًا، بانخفاض 2.16% خلال الأسبوع الماضي وأدنى مستوى أسبوعي عند 3613.99 دولارًا، بحسب بيانات «جولد برايس».',
  'والعامل الحاكم في الأسبوع المقبل هو توقعات الفائدة الأميركية: الرهان على رفع في يناير بلغ 84% بحسب أداة FedWatch، بعد تصريحات لمسؤولي الاحتياطي الفيدرالي أشارت إلى استمرار الحاجة لكبح التضخم. وبيانات التضخم (PCE) المتوقعة الأسبوع المقبل هي الاختبار الأهم، لأنها تحدد ما إذا كان الرفع قادمًا أم لا.',
  'وفي المقابل، أي تصعيد جديد في مضيق هرمز قد يعيد الطلب على الذهب كملاذ آمن. الأسبوع الماضي شهد ضرب 8 ناقلات على الأقل في يوم واحد، وارتفع برنت أكثر من 6%، وهي عوامل تدفع عادة إلى شراء المعدن، لكنها حتى الآن لم تكف لتغليب كفة الصعود على ضغط العوائد.',
  'وبحساب سعر الجرام عيار 21 من الأونصة عند 3657.88 دولارًا وسعر صرف 54.10 جنيهًا، يكون السعر النظري نحو 5568 جنيهًا قبل المصنعية، أي أن السوق يتداول أعلى منه بنحو 232 جنيهًا، أو 4.2%. والحساب تقديري (3657.88 × 54.10 ÷ 31.1035 × 0.875) ومن إعدادنا وليس سعرًا رسميًا.',
  'والأسعار المعلنة لا تشمل المصنعية التي تتراوح بين 100 و150 جنيهًا في الجرام وتختلف من تاجر لآخر، لذا يُستحسن تأكيد السعر النهائي مع المحل قبل أي معاملة، خصوصًا مع بداية أسبوع يتوقع فيه المتعاملون تحركًا أكبر.',
 ],
 sources=[('مصراوي (أسعار الذهب)','https://www.masrawy.com/gold'),
          ('صدى البلد (الدولار)','https://elbaladtv.net/currency'),
          ('Goldprice.dev (إغلاق الجمعة)','https://goldprice.dev/blog/gold-weekly-2026-12-18'),
          ('CNBC (توقعات الفائدة وبيانات PCE)','https://www.cnbc.com/2026/12/18/gold-price-today-federal-reserve-metals.html')])

mine=art(
 slug='chinakuri-mine-dec20',lang='ar',cat='عالمي',
 title='منجم تشيناكوري: انتشال 35 جثة في اليوم الثامن و7 عمال ما زالوا مفقودين والشرطة تبحث عن مدير الشركة',
 desc='انتشلت فرق الإنقاذ 35 جثة من منجم تشيناكوري رقم 3 في ولاية البنغال الغربية حتى صباح الأحد 20 ديسمبر 2026، مع بقاء 7 عمال مفقودين في اليوم الثامن، ووصول فرق الإنقاذ إلى أعمق نقطة في المنجم، والشرطة تبحث عن مدير الشركة ومسؤول عن توريد العمال.',
 date_display='20 ديسمبر 2026',
 paras=[
  'انتشلت فرق الإنقاذ 35 جثة من منجم تشيناكوري رقم 3 للفحم في منطقة أسانسول بولاية البنغال الغربية الهندية حتى صباح الأحد 20 ديسمبر 2026، بعد انتشال جثة إضافية واحدة، بحسب النشرة الرسمية لشركة «إيسترن كولفيلدز» المالكة للمنجم.',
  'وقالت «إيكونوميك تايمز» و«إنديا توداي» إن 7 عمال ما زالوا مفقودين، وإن الحصيلة النهائية المتوقعة 42 قتيلًا: 35 انتُشلت جثثهم و7 ما زالوا تحت الأرض. وكانت الفرق قد وصلت صباح الأحد إلى أعمق نقطة في المنجم للمرة الأولى منذ الانفجار الذي وقع صباح الأحد 13 ديسمبر.',
  'ويعمل تحت الأرض ثلاث فرق إنقاذ من خدمات إنقاذ المناجم والجيش الهندي وقوة الاستجابة الوطنية للكوارث، مع ثلاث فرق أخرى في وضع الاستعداد، بحسب النشرة الرسمية. وأعاقت المياه المتجمعة والغازات السامة والبنية التحتية المتضررة العمل لثمانية أيام.',
  'وفي تطور قانوني، قال رئيس وزراء الولاية سوفيندو أدهيكاري إن الشرطة ألقت القبض على المدير الإداري السابق للشركة، أبواده ثاكور، وإنها تبحث عن المدير الحالي ألوك أجاروال، وإنها احتجزت أحد أقاربه بالتعاون مع شرطة ولاية أوديشا للاشتباه في مساعدته على الهروب.',
  'وأضاف أدهيكاري أن الأولوية الثانية هي القبض على مقاول توريد العمال واجد علي، لمعرفة ما لديه من معلومات عن أعداد العاملين داخل المنجم لحظة الانفجار. وكانت الشرطة قد سجلت قضية جنائية ضد سبعة أشخاص، ثم صدر أمر من المحكمة ضد ثلاثة آخرين.',
  'وقالت السلطات إن الانفجار وقع على الأرجح بسبب تراكم غاز الميثان، وإن التحقيق جارٍ لتحديد ما إذا كانت إجراءات السلامة والتهوية قد تم تجاهلها قبل الحادث، وسط تقارير عن شكاوى سابقة من سوء التهوية داخل منجم يعمل منذ عقود.',
  'ووجهت حكومة الولاية انتقادات لشركة «إيسترن كولفيلدز» الحكومية بسبب سجلات الورديات، إذ تقول عائلات الضحايا إن الكشوف لا تطابق أسماء من كانوا داخل المنجم، وهو ما جعل تحديد عدد المفقودين صعبًا في الأيام الأولى.',
  'ويعيد الحادث، وهو الأسوأ في مناجم الفحم الهندية منذ سنوات، ملف سلامة العمال إلى الواجهة في بلد يعتمد على الفحم في أكثر من 70% من توليد الكهرباء، ويعمل فيه مئات الآلاف في مناجم حكومية قديمة.',
 ],
 sources=[('India Today','https://www.indiatoday.in/india/story/chinakuri-mine-blast-35-bodies-recovered-army-divers-tackle-flooding-3065168-2026-12-20'),
          ('Business Standard','https://www.business-standard.com/india-news/india-news-chinakuri-coal-mine-blast-35-bodies-recovered-bengal-cm-arrests-rescue-126122000212_1.html'),
          ('Economic Times','https://economictimes.indiatimes.com/news/india/chinakuri-coal-mine-blast-35-bodies-recovered-seven-still-missing-as-rescue-operation-enters-eighth-day/articleshow/136888893.cms')])

oil=art(
 slug='hormuz-week-ahead-dec20',lang='en',cat='World',
 title='Oil posts 5.5% weekly gain as Iran escalates Hormuz attacks and supply tightens',
 desc='Brent closed the week near $90 a barrel with a gain of about 5.5% after Iran hit at least eight tankers in 24 hours, while the IEA put November global oil supply 2.3 million barrels a day lower, reversing almost all of October\'s recovery.',
 date_display='20 December 2026',
 paras=[
  'Oil prices posted a weekly gain of more than 5 per cent, with Brent up about 5.5 per cent, after Iran escalated attacks on commercial vessels in the Strait of Hormuz and fresh data showed global supply tightening.',
  'Brent settled at $90.01 a barrel on Friday, up 0.4 per cent on the day, while US West Texas Intermediate ended at $81.25, down 0.3 per cent but up more than 5 per cent for the week, according to The Business Times and The National.',
  'Iran struck at least eight oil tankers in 24 hours on Thursday, the highest single-day count since the conflict began in February, with six of the eight carrying crude, maritime security sources said. The Revolutionary Guards described the incidents as mines rather than missile strikes.',
  'The attacks reversed part of the mid-week slump that had pushed Brent to a four-month low of $82.61 on oversupply worries. The benchmark remains well below its 2022 peak settlement of $118.03 a barrel.',
  'Supply data added to the move: global oil supply fell by 2.3 million barrels a day in November, reversing nearly all of October\'s recovery, according to the International Energy Agency. JPMorgan, however, noted that the region\'s crude exports are still running at 110 per cent of pre-war levels, with Iranian seaborne exports effectively at zero.',
  'Analysts describe the current move as a geopolitical risk premium rather than a physical shortage. Tim Waterer of KCM Trade said the attacks "appear to be adding to the geopolitical risk premium rather than causing material disruption to flows through the Strait of Hormuz".',
  'The market now faces two competing forces into the new week: further escalation in the Gulf, which would keep a premium in prices, and expectations of a supply surplus in 2027, which several analysts say could push crude back down once the immediate risk fades.',
  'For import-dependent economies, including Egypt, a sustained Brent above $90 feeds into fuel import bills and eventually into domestic petroleum pricing, though the pass-through lags because local pricing committees use an earlier average rather than a single day\'s price.',
 ],
 sources=[('The National','https://www.thenationalnews.com/business/energy/2026/12/19/oil-prices-post-5-per-cent-weekly-gain-as-iran-escalates-hormuz-attacks/'),
          ('The Business Times','https://www.businesstimes.com.sg/companies-markets/energy-commodities/oil-set-weekly-gain-middle-east-tanker-attacks'),
          ('CNBC','https://www.cnbc.com/2026/12/18/oil-price-today-wti-brent-hormuz.html')])

for a in (gold,mine,oil):
    arts=[x for x in arts if x['slug']!=a['slug']]
arts=[gold,mine]+[a for a in arts if a['lang']=='ar']+[oil]+[a for a in arts if a['lang']=='en']
for lang in ('ar','en'):
    for i,a in enumerate([x for x in arts if x['lang']==lang]): a['rank']=i
json.dump(arts,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('total',len(arts))
