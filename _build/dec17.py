# 17 Dec 2026 batch: gold+dollar (AR), Chinakuri mine follow-up (AR), Zaporizhzhia strikes (EN)
import json, os, datetime
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'articles.json')
arts=json.load(open(P,encoding='utf-8'))
PUB='2026-12-17T07:30:00+02:00'
def art(**kw):
    a=dict(date_iso='2026-12-17',pub_iso=PUB,mod_iso=PUB,twin=None,rank=0)
    a.update(kw); return a

gold=art(
 slug='gold-dollar-dec17',lang='ar',cat='أسعار الذهب',
 title='الذهب يهبط 40 جنيهًا للعيار 21 إلى 5820 والدولار يتراجع 4 قروش قبل قرار المركزي',
 desc='هبط سعر الذهب في مصر في تعاملات الخميس 17 ديسمبر 2026 نحو 40 جنيهًا، ليصل عيار 21 إلى 5820 جنيهًا للبيع و5780 جنيهًا للشراء، بحسب جدول «مصراوي» في الخامسة وربع صباحًا، في وقت يتراجع فيه الدولار 4 قروش قبل قرار لجنة السياسة النقدية.',
 date_display='17 ديسمبر 2026',
 paras=[
  'هبط سعر الذهب في مصر في تعاملات الخميس 17 ديسمبر 2026 نحو 40 جنيهًا في الجرام، ليصل عيار 21 إلى 5820 جنيهًا للبيع و5780 جنيهًا للشراء، بحسب جدول «مصراوي» المحدَّث في الخامسة و21 دقيقة صباحًا. وهذا أدنى مستوى للعيار 21 منذ بداية الأسبوع، بعد أن كان 5860 جنيهًا للبيع أمس الأربعاء.',
  'وسجل عيار 24 نحو 6650 جنيهًا للبيع و6605 جنيهات للشراء بتراجع 45 جنيهًا، وعيار 18 نحو 4990 جنيهًا للبيع و4955 جنيهًا للشراء بتراجع 35 جنيهًا، وعيار 14 نحو 3880 جنيهًا للبيع و3855 جنيهًا للشراء، وعيار 10 نحو 2770 جنيهًا للبيع و2750 جنيهًا للشراء. وتراجع الجنيه الذهب 320 جنيهًا إلى 46,560 جنيهًا للبيع و46,240 جنيهًا للشراء.',
  'وفي سوق الصرف، سجل الدولار في البنك الأهلي المصري 54.15 جنيهًا للشراء و54.25 جنيهًا للبيع، بتراجع 4 قروش عن مستوى 54.19 جنيهًا للشراء الذي سجله أمس، بحسب «صوت الدعاة» و«صدى البلد». ومسار الأسبوع كان متذبذبًا: 53.95 جنيهًا الأحد 13 ديسمبر، ثم 54.27 الإثنين، ثم 54.19 الأربعاء، ثم 54.15 اليوم.',
  'ويأتي هذا التراجع في اليوم الذي تحسم فيه لجنة السياسة النقدية بالبنك المركزي المصري أسعار الفائدة في آخر اجتماعات 2026، وهو حدث يترقبه السوق لأنه يحدد اتجاه الجنيه وتكلفة الاستيراد في الأسابيع المقبلة. ويرى متعاملون أن أي تثبيت للفائدة سيبقي الضغط على الجنيه محدودًا، بينما يعني الرفع دعمًا إضافيًا للعملة المحلية على حساب تكلفة الاقتراض.',
  'عالميًا، تعافى الذهب قليلًا بعد هبوط حاد: صعدت الأونصة نحو 0.3% إلى 3667.73 دولارًا في تعاملات سنغافورة فجر الخميس، بعد أن لامست أدنى مستوى لها منذ 2 ديسمبر يوم الأربعاء، بحسب «ماركتس دوت كوم». وجاء الهبوط السابق بعد بيانات مبيعات التجزئة الأميركية التي جاءت مسطحة عند مستوى أعلى من التوقعات، ما قلل الحاجة إلى الملاذات الآمنة.',
  'ويترقب السوق اليوم قرارين مهمين: البنك المركزي الأوروبي وبنك إنجلترا، وكلاهما يعلن أسعار الفائدة الخميس. أي إشارة إلى تثبيت أطول في أوروبا ستدعم اليورو على حساب الدولار، وهو ما ينعكس عادة على الذهب بالصعود لأنه مقوم بالدولار.',
  'وبحساب سعر الجرام عيار 21 من الأونصة عند 3667.73 دولارًا وسعر صرف 54.15 جنيهًا، يكون السعر النظري نحو 5587 جنيهًا قبل المصنعية، أي أن السوق يتداول أعلى منه بنحو 233 جنيهًا، أو 4.2%. والحساب تقديري: 3667.73 × 54.15 ÷ 31.1035 × 0.875، وهو من إعدادنا وليس سعرًا رسميًا.',
  'والأسعار المعلنة لا تشمل المصنعية التي تتراوح بين 100 و150 جنيهًا في الجرام وتختلف من تاجر لآخر، لذا يُستحسن تأكيد السعر النهائي مع المحل قبل أي معاملة، خصوصًا في يوم يتحرك فيه السعر أكثر من مرة.',
 ],
 sources=[('مصراوي (أسعار الذهب)','https://www.masrawy.com/gold'),
          ('صوت الدعاة (الدولار)','https://www.doaah.com/2026/12/17/%D8%B3%D8%B9%D8%B1-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D8%A7%D8%B1-%D8%A7%D9%84%D9%8A%D9%88%D9%85-%D8%A7%D9%84%D8%AE%D9%85%D9%8A%D8%B3-17-%D8%AF%D9%8A%D8%B3%D9%85%D8%A8%D8%B1-2026-%D9%87%D8%A8%D9%88/'),
          ('صدى البلد (حركة الدولار 7 أيام)','https://elbaladtv.net/currency'),
          ('Markets.com (الذهب العالمي)','https://secure.markets.com/news/gold-price-today-december-17-2026'),
          ('القاهرة مباشر (اجتماع المركزي)','https://www.cairomubasher.com/271643')])

mine=art(
 slug='chinakuri-mine-dec17',lang='ar',cat='عالمي',
 title='لغاز السام يعطّل الإنقاذ في منجم تشيناكوري الهندي: 18 قتيلًا و60 محاصرًا تحت الأرض',
 desc='قالت السلطات الهندية إن عمليات الإنقاذ في منجم تشيناكوري رقم 3 في ولاية البنغال الغربية لم تحرز تقدمًا يُذكر الخميس 17 ديسمبر 2026، بعد انفجار الأحد أسفر عن 18 قتيلًا على الأقل وترك ما يصل إلى 60 عاملًا محاصرين، مع تجاوز أول أكسيد الكربون 40 ضعف الحد المسموح.',
 date_display='17 ديسمبر 2026',
 paras=[
  'لم تحرز عمليات الإنقاذ في منجم تشيناكوري رقم 3 للفحم في منطقة كولتي بمديرية باشيم باردهامان في ولاية البنغال الغربية الهندية تقدمًا يُذكر يوم الخميس 17 ديسمبر 2026، بعد ثلاثة أيام من انفجار أسفر عن 18 قتيلًا على الأقل وترك ما يصل إلى 60 عاملًا تحت الأرض، بحسب رويترز.',
  'وقال براناف كومار، مفوض شرطة منطقة أسانسول-دورجابور التي يقع فيها المنجم، لرويترز: «لم يكن هناك تقدم كبير منذ الأربعاء. الفرق ما زالت بحاجة للوصول إلى نهاية المنجم، وأعمال الإصلاح جارية لفتح الطريق». وأضاف أن جهود السيطرة على الغاز السام اكتملت بنحو 60%.',
  'العائق الأكبر هو أول أكسيد الكربون: مستوياته في عدة أجزاء من المنجم تجاوزت 40 ضعف الحد المسموح به، بحسب خبراء نقلت عنهم الصحيفة. وذكر مسؤولون تحدثوا لرويترز بشكل خاص أن فرص العثور على أحياء باتت ضعيفة، وهو ما لم تعلنه السلطات رسميًا بعد.',
  'وأُعيد انتشال 17 جثة مساء الثلاثاء والأربعاء، بينما تُوفي عامل واحد في الانفجار الذي وقع صباح الأحد، ليصل الإجمالي إلى 18. ولم تُرصد جثث أخرى حتى صباح الخميس، وقال كومار إن اختبارات الحمض النووي جارية لتحديد هوية الضحايا، مع تحقيق في أسباب الانفجار.',
  'وكانت تقارير سابقة قد ذكرت أن تسرب غاز وأدخنة سبقت الانفجار، وأن عمالًا اشتكوا من ظروف تهوية سيئة داخل المنجم التابع لشركة إيسترن كولفيلدز المحدودة (ECL) الحكومية، وهي أكبر منتج للفحم في الهند. وتنقل «تايمز أوف إنديا» أن الجثث وصلت إلى سطح المنجم على دفعات خلال الليل.',
  'وحادث تشيناكوري واحد من أسوأ حوادث المناجم في الهند خلال السنوات الأخيرة، ويعيد إلى الواجهة ملف سلامة العمال في مناجم الفحم الحكومية، خصوصًا في مناجم قديمة تعمل منذ عقود وتحتاج إلى تحديث أنظمة التهوية والإنذار المبكر.',
  'وتعهدت حكومة الولاية بفتح تحقيق كامل وتقديم تعويضات لأسر الضحايا، بينما طالبت نقابات العمال بمراجعة شاملة لإجراءات السلامة في كل مناجم الشركة قبل استئناف العمل في المنجم المنكوب.',
  'ولم تعلن السلطات حتى الآن حصيلة نهائية للمفقودين، وهو ما يترك الأسر في حالة ترقب، إذ تقول رويترز إن العدد المحاصر يُقدَّر بنحو 60 عاملًا استنادًا إلى سجلات الوردية التي كانوا يعملون فيها لحظة الانفجار.',
 ],
 sources=[('The Hindu BusinessLine / رويترز','https://www.thehindubusinessline.com/news/national/toxic-gas-hampers-rescue-operations-at-west-bengal-coal-mine-blast-site/article71825564.ece'),
          ('Times of India','https://timesofindia.indiatimes.com/city/kolkata/chinakuri-mine-spews-17-more-bodies-toll-climbs-to-18-rescue-attempt-hobbled-by-soaring-heat-and-toxic-gas/articleshow/136802749.cms'),
          ('رويترز عبر ياهو','https://www.yahoo.com/news/world/articles/india-coal-mine-rescue-hampered-031439267.html')])

zap=art(
 slug='zaporizhzhia-strikes-dec17',lang='en',cat='World',
 title='Russian strikes on Zaporizhzhia kill one and injure 23, including two children',
 desc='Russian strikes killed one person and injured 23, two of them children, overnight in the southeastern Ukrainian city of Zaporizhzhia, regional governor Mykhailo Semikin said on 17 December 2026, as Moscow pressed to take the rest of the region.',
 date_display='17 December 2026',
 paras=[
  'Russian strikes killed one person and injured more than 20 overnight in Ukraine\'s southeastern city of Zaporizhzhia, regional governor Mykhailo Semikin said on Telegram on Thursday 17 December 2026, as Russia kept up efforts to bring the area under full control.',
  'Semikin later put the number of injured in the region at 23, including two children, with casualties also reported elsewhere in the city. Ukrainian media reported the same figure during the morning, citing regional authorities.',
  'Reuters video from one of the sites showed rescuers working beside a damaged five-storey residential building, with fires and burnt cars nearby as residents carried belongings out in the dark. Local reports said the strikes hit the Shevchenkivskyi and Kosmichnyi districts and other parts of the city.',
  'The city has been hit regularly at all hours, residents said. "He wants us to capitulate, for Ukraine to surrender," Svitlana, 70, who lived in one of the damaged buildings, told Reuters, referring to Russian President Vladimir Putin. "Now he is frightening Zaporizhzhia."',
  'Russia denies deliberately targeting civilians. Moscow says it strikes military and energy infrastructure, though Ukrainian officials report civilian casualties in almost every large attack on the city.',
  'Putin has said he expects to take the whole of the Zaporizhzhia region, which Russia claimed to annex in September 2022 along with three other Ukrainian regions but has never fully controlled, and that capturing the rest of the Donetsk region remains a priority.',
  'In an interview with Reuters on Tuesday, Ukrainian President Volodymyr Zelenskiy rejected Moscow\'s claims that its forces were about 2 km from the city, putting the distance at roughly 23 km. CIA Director John Ratcliffe has described the war as a "strategic stalemate".',
  'The strike came as diplomatic efforts to end the war continued without a breakthrough, and as winter conditions raise the cost of damage to power and heating infrastructure in frontline cities such as Zaporizhzhia.',
 ],
 sources=[('Reuters via ThePrint','https://theprint.in/world/more-than-20-injured-as-russian-strikes-batter-southeastern-ukraine/3128913/'),
          ('XAB.info (casualty toll)','https://xab.info/en/posts/zaporizhzhia-night-russian-strike'),
          ('CGTN','https://news.cgtn.com/news/2026-12-17/news-1SWuDSs5VEk/p.html')])

for a in (gold,mine,zap):
    arts=[x for x in arts if x['slug']!=a['slug']]
arts=[gold,mine]+[a for a in arts if a['lang']=='ar']+[zap]+[a for a in arts if a['lang']=='en']
for lang in ('ar','en'):
    for i,a in enumerate([x for x in arts if x['lang']==lang]): a['rank']=i
json.dump(arts,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('total',len(arts))
