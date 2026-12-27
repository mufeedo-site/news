# 27 Dec 2026 batch: Egypt 2030 programme targets (AR), Taiz school strike (AR), Hezbollah chief of staff killed (EN)
import json, os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'articles.json')
arts=json.load(open(P,encoding='utf-8'))
PUB='2026-12-27T09:00:00+02:00'
def art(**kw):
    a=dict(date_iso='2026-12-27',pub_iso=PUB,mod_iso=PUB,twin=None,rank=0)
    a.update(kw); return a

egy=art(
 slug='egypt-2030-dec27',lang='ar',cat='اقتصاد',
 title='مستهدفات مصر 2030: نمو 7% وتضخم 7% وبطالة 5.5%.. ما الذي يجب أن يتحقق لتصدق الأرقام؟',
 desc='أعلنت الحكومة مستهدفات البرنامج الوطني للتحول الاقتصادي 2027-2030: نمو 7% وتضخم 7% وبطالة 5.5% وخفض فوائد الدين من 68% من الإيرادات إلى 43% بحلول 2030، مقابل 5.1% نموًا و13.5-14% تضخمًا اليوم.',
 date_display='27 ديسمبر 2026',
 paras=[
  'أعلن رئيس الوزراء مصطفى مدبولي، في مؤتمر بجامعة القاهرة يوم 24 ديسمبر 2026، مستهدفات البرنامج الوطني للتحول الاقتصادي للفترة 2027-2030، وهو برنامج يحمل عنوان «المواطن أولاً» ويقوم على ثلاثة محاور: تحسين الخدمات، وتوفير فرص العمل اللائقة، ورفع دخول المواطنين.',
  'الأرقام المعلنة واضحة وقابلة للمحاسبة: رفع نمو الاقتصاد من 5.1% في العام المالي الماضي إلى 5.4% هذا العام ثم إلى نحو 7% في 2030، وخفض التضخم من 13.5% إلى 14% حاليًا إلى 7%، وخفض البطالة إلى 5.5%، وخفض عجز الحساب الجاري من 5.1% إلى 2.3% من الناتج.',
  'وأهم بند في البرنامج هو مدفوعات الفوائد: تنخفض من 68% من الإيرادات اليوم إلى 43% بحلول 2030، وهو ما يعني أن الحكومة ستحتفظ بنحو ربع إيراداتها لإنفاقها على الصحة والتعليم والحماية الاجتماعية والإسكان والصرف الصحي بدلًا من سداد الفوائد. وبحسب البيان، يرتفع «الحيز المالي» من 2.3 تريليون جنيه إلى 4.8 تريليون جنيه بحلول العام المالي 2029/2030.',
  'ولأن النمو لا يأتي من الفراغ، حدد البرنامج مصادر التمويل: رفع نسبة الاستثمار الكلي من 12.7% من الناتج إلى نحو 20%، ورفع مساهمة القطاع الخاص في الاستثمارات من 58% إلى 67%، ورفع الإيرادات الضريبية من 13% إلى 15% من الناتج عبر توسيع القاعدة الضريبية لا عبر رفع الأسعار فقط، بحسب ما قاله مدبولي.',
  'والبرنامج يستند إلى خمسة قطاعات إنتاجية وخدمية: الصناعة، والزراعة، والسياحة، والاتصالات وتكنولوجيا المعلومات، والطاقة، مع أولوية للتنمية البشرية. وتعتزم الحكومة إقرار نحو 20 إجراءً تنظيميًا وتعديلًا تشريعيًا في أربع سنوات لتحسين مناخ الاستثمار والحياد التنافسي.',
  'والسياق الذي تُعلن فيه هذه الأرقام مهم: التضخم عند 13.5% إلى 14%، والدولار عند 53.88 جنيهًا كمتوسط رسمي صباح اليوم الأحد 27 ديسمبر، والذهب عيار 21 عند 5640 جنيهًا، وكلها أرقام أعلى بكثير من مستهدفات 2030. أي أن البرنامج يفترض مسارًا نزوليًا طويلًا في التضخم وأسعار الفائدة، وهو المسار الذي يحدد إن كانت الأرقام ستتحقق.',
  'والنقطة الأصعب في البرنامج هي معادلة النمو والتضخم معًا: الوصول إلى 7% نمو مع 7% تضخم يعني نموًا حقيقيًا قويًا مع استقرار سعري، وهذا يحتاج استثمارًا يزيد 7 نقاط مئوية من الناتج في أربع سنوات، أي ما يعادل مئات المليارات من الجنيهات سنويًا، مصدرها الأساسي القطاع الخاص المحلي والأجنبي لا الدولة.',
  'وهنا يظهر التحدي الثاني: خفض فوائد الدين إلى 43% من الإيرادات يمكن أن يأتي من طريقين، إما خفض أسعار الفائدة مع تراجع التضخم، وإما زيادة الإيرادات. الطريق الأول أسرع لكنه مرهون بمسار التضخم العالمي والمحلي، والثاني يحتاج توسيع القاعدة الضريبية إلى 15% من الناتج دون إبطاء النشاط الاقتصادي، وهي معادلة حساسة في اقتصاد معظمه غير رسمي.',
  'أما الحساب الجاري، فخفض عجز الحساب الجاري من 5.1% إلى 2.3% يعتمد على ثلاثة مصادر: تحويلات المصريين بالخارج، التي بلغت 42.5 مليار دولار في يناير-أكتوبر 2026، والصادرات، وإيرادات قناة السويس التي تأثرت بتراجع الملاحة في البحر الأحمر. أي أن أي تصعيد إقليمي جديد في البحر الأحمر يضرب أحد أعمدة البرنامج مباشرة.',
  'وللمواطن، ما يعنيه هذا عمليًا: إذا تحقق مسار التضخم النزولي، فأسعار الفائدة تنخفض، وهو ما يقلل تكلفة الاقتراض ويضعف جزئيًا جاذبية الودائع بالجنيه، ويؤثر على سعر الذهب والعقار. وإذا جاء النمو من الاستثمار الخاص والتصدير، ففرص العمل تتحسن. أما إذا جاء النمو من الإنفاق الحكومي فقط، فالتضخم سيعود ولن تتحقق الأرقام.',
  'ومن المهم التفريق بين المستهدف والالتزام: البرنامج ليس قانونًا ملزمًا، والحكومات السابقة أعلنت مستهدفات مشابهة في برامج سابقة. المعيار الحقيقي هو الأرقام السنوية في الموازنة وأداء التضخم كل ثلاثة أشهر، وليس المؤتمر الصحفي. أول اختبار حقيقي سيكون موازنة العام المالي القادم وأرقام الربع الأول من 2027.',
  'ما يستحق المتابعة: هل يبدأ البنك المركزي دورة خفض أسعار الفائدة في النصف الأول من 2027، وكيف ستتعامل الحكومة مع ملف الدعم والأجور (أشار مدبولي إلى زيادات تُستعرض من أول يوليو)، وهل ترتفع مساهمة القطاع الخاص فعليًا أم تبقى عند 58%. هذه ثلاثة أرقام ستحدد إن كان البرنامج خريطة طريق أم إعلانًا.',
 ],
 sources=[('جريدة المال (تفاصيل المستهدفات)','https://almalnews.com/2156006/%D8%B1%D8%A6%D9%8A%D8%B3-%D8%A7%D9%84%D9%88%D8%B2%D8%B1%D8%A7%D8%A1-%D8%A7%D9%84%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A-%D9%84%D9%84%D8%AA%D8%AD%D9%88%D9%84-%D8%A7%D9%84%D8%A7%D9%82%D8%AA%D8%B5%D8%A7%D8%AF%D9%8A-%D9%8A%D8%B3%D8%AA%D9%87%D8%AF%D9%81/'),
          ('فيتو (تصريحات مدبولي)','https://www.vetogate.com/5797994'),
          ('إيجي توداي (جدول المستهدفات الكامل)','https://www.egy2day.com/national-economic-transformation-programme-2027-2030/'),
          ('صدى البلد (سعر الدولار)','https://elbaladtv.net/currency'),
          ('مصراوي (أسعار الذهب)','https://www.masrawy.com/gold')])

taiz=art(
 slug='taiz-school-dec27',lang='ar',cat='عالمي',
 title='مقتل 7 وإصابة 60 في ضربة على مدرسة تؤوي نازحين بتعز.. والمعارك تصل إلى مشارف المدينة',
 desc='قالت القوات الحكومية اليمنية إن ضربة بطائرة مسيّرة للحوثيين على مدرسة تؤوي نازحين في تعز قتلت 7 مدنيين وأصابت 60، بينما نفى مسؤول حوثي المسؤولية وألقاها على طيران التحالف، مع سيطرة الحوثيين على جبل العروس المطل على المدينة.',
 date_display='27 ديسمبر 2026',
 paras=[
  'قتل سبعة مدنيين على الأقل وأصيب 60 آخرون في ضربة استهدفت مدرسة تؤوي نازحين في مجمع السينة التعليمي بمدينة تعز جنوب غرب اليمن، مساء السبت 26 ديسمبر 2026، بحسب ما أعلنه المتحدث باسم القوات الحكومية اليمنية ماجد النزيلي.',
  'وقال النزيلي في بيان على منصة إكس إن الضربة نفذتها جماعة الحوثي بطائرة مسيّرة، وإن الجماعة تواصل قصف الأحياء السكنية في المدينة. وأضاف أن ستة مدنيين آخرين، بينهم ثلاث نساء وطفلان، أصيبوا في قصف حوثي على مناطق متفرقة من تعز في اليوم نفسه.',
  'في المقابل، نفى مسؤول عسكري في جماعة الحوثي، تحدث لوكالة «شينخوا» بشرط عدم ذكر اسمه، المسؤولية عن الضربة، وألقى بها على طائرات التحالف بقيادة السعودية، وقال إن الغارات الجوية السعودية تكثفت في المحافظة خلال الأيام الماضية. ولم يصدر تعليق مستقل من التحالف أو الأمم المتحدة يحدد الجهة المسؤولة.',
  'والضربة تأتي في توقيت حرج: سكان تعز فروا من منازلهم ليلًا بعد أن سيطر الحوثيون على جبل العروس الاستراتيجي المطل على المدينة، ومحاولة التقدم نحو الأحياء السكنية، وهو أقرب موقع وصلت إليه الجماعة إلى السيطرة على المدينة المحاصرة منذ تجدد القتال في سبتمبر الماضي، بحسب «الجارديان».',
  'وتقع المدرسة في منطقة تؤوي نازحين من أحياء أخرى في المحافظة، وهو ما يجعل المدنيين في تعز بين قصف الحوثيين من الشرق والغارات الجوية من الغرب. وقبل هذه الضربة بأيام، قُتل نازحون في ضربة على تجمع للنازحين يوم الأربعاء، وهي الضربة التي ألقت الجماعة المسؤولية فيها على التحالف.',
  'وأعلن النزيلي أن قوات الحكومة نفذت 723 ضربة في سبع محافظات ضمن عملية «فجر اليمن»، وقال إنها أدت إلى «تحييد» 615 من قادة ومقاتلي الحوثي، منهم 498 في تعز، وتدمير أو تعطيل 134 قطعة عسكرية. وهذه أرقام تصدر عن طرف في الحرب ولم يتم التحقق منها من مصدر مستقل.',
  'ويعود التصعيد إلى سبتمبر 2026، حين استأنف الحوثيون العمليات العسكرية ووسعوا سيطرتهم على مناطق استراتيجية في محيط تعز وعلى ساحل البحر الأحمر، بعد أشهر من هدوء نسبي. والمدينة محاصرة منذ سنوات، ويعتمد سكانها على ممرات إنسانية ضيقة للإمدادات.',
  'وبالنسبة للمنطقة، تعز ليست ملفًا محليًا فقط: السيطرة الحوثية على مزيد من المرتفعات المطلة على المدينة تعني قدرة على قصف الطرق الرئيسية، وتدفق أكبر للنازحين نحو الجنوب، وضغط إضافي على المنظمات الإنسانية التي تعمل أصلًا بموارد محدودة.',
  'ويأتي هذا في وقت تتعدد فيه جبهات الجماعة: هجمات على منشآت طاقة سعودية، ومحاولات استهداف الرياض بصواريخ وطائرات مسيّرة (أسقط التحالف واحدة منها الجمعة)، وقتال بري في تعز ومأرب. أي أن الحوثيين يقاتلون على ثلاث جبهات في وقت واحد، وهو ما يفسر تعنتهم في المفاوضات وغياب أي مسار سياسي قريب.',
  'ولم يصدر حتى الآن موقف أممي جديد يدين الحادثة أو يطالب بتحقيق مستقل، وهو النمط المعتاد في حوادث مشابهة خلال السنوات الماضية: إدانة من الحكومة، نفي من الجماعة، وصمت دولي يتكرر مع كل حصيلة جديدة.',
  'ما يستحق المتابعة: هل تسقط تعز فعليًا في الأيام القادمة أم تتحول المعركة إلى حرب شوارع طويلة، وهل يرد التحالف على استهداف الرياض بغارات أوسع، وأي تحقيق مستقل يمكن أن يحدد من أطلق الضربة على المدرسة. أي من هذه الملفات سيكون له أثر مباشر على أسعار النفط والشحن في البحر الأحمر.',
 ],
 sources=[('The Guardian','https://www.theguardian.com/world/2026/dec/26/houthi-drone-strike-reportedly-kills-seven-at-school-in-yemeni-city-of-taiz'),
          ('Anadolu (بيان الجيش اليمني)','https://mobile.aa.com.tr/en/middle-east/7-civilians-killed-60-injured-in-houthi-attack-on-school-in-yemen-s-taiz-army/4171823'),
          ('Xinhua (نفي الحوثيين)','http://english.news.cn/20261227/df1a5be5d60f4dce8518bbda7a097dd9/c.html'),
          ('The Hindu','https://www.thehindu.com/news/international/seven-killed-60-wounded-in-houthi-drone-strike-on-school-in-yemens-taiz-government-says/article71859599.ece')])

hez=art(
 slug='hezbollah-commander-dec27',lang='en',cat='World',
 title='Israel kills Hezbollah\'s chief of staff in a strike near Beirut, its deepest since the June ceasefire',
 desc='Hezbollah confirmed that its military chief of staff, Bilal Abu Issa, was killed in an Israeli strike on an apartment in Dohat al-Hoss, Mount Lebanon, the closest such strike to Beirut since the June ceasefire and the first senior killing under Israel\'s new prime minister.',
 date_display='27 December 2026',
 paras=[
  'Hezbollah confirmed on Sunday that its military chief of staff was killed in an Israeli air strike on an apartment building in Dohat al-Hoss, in the Mount Lebanon area south of Beirut, the closest such strike to the Lebanese capital since Israel and Lebanon agreed a US-brokered ceasefire in June.',
  'The Israeli military said on Saturday that it had struck Bilal Abu Issa "at a hideout in the Mount Lebanon area in order to remove an immediate threat". Hezbollah\'s confirmation came hours later, describing him as a "senior Jihadi commander" killed in a "treacherous Israeli attack". Hezbollah gave his full name as Mohammed Ali Sharf and said a public funeral would be held in southern Lebanon on Sunday.',
  'Abu Issa became chief of staff about a year ago, after an Israeli strike in Beirut killed his predecessor, Haytham Ali Tabatabai. He was second in command to Hezbollah secretary-general Naim Qassem, and is the third Hezbollah military chief Israel has killed since October 2023.',
  'An Israeli military official told a press conference that "over the past several months, we have identified repeated attempts by Hezbollah to rebuild its military capabilities, and Bilal Abu Issa was, of course, the engine behind those efforts", adding that his activities posed "a direct threat to Israeli civilians". Israel said its forces were on alert for a possible response and issued safety instructions for communities near the border.',
  'The strike is the first on a senior Hezbollah figure since Gadi Eisenkot became prime minister on 10 December, replacing Benjamin Netanyahu. Israeli newspaper Israel Hayom reported that the political leadership approved the operation and that the United States was notified in advance.',
  'Lebanon\'s state-run National News Agency said the attack hit an apartment building in Dohat al-Hoss. Local television reported three people killed. At the scene, a resident of a neighbouring block described hearing warplanes from the direction of south Lebanon moments before the explosion, and said he had seen at least two bodies and a woman taken to hospital. Casualty figures could not be independently confirmed.',
  'Israel carries out near-daily strikes and demolitions in Lebanon in what it describes as enforcement of the ceasefire, generally inside or along the security zone it holds in the south. Saturday\'s strike was different in location and target: it hit a densely populated area on the edge of the capital and killed the group\'s most senior military figure.',
  'The same day, Israel said it struck a senior Hamas commander in Gaza City, identified by Israeli Channel 12 as Shakib al-Awiwi, who was responsible for Hamas\'s West Bank affairs. Palestinian medical sources said al-Awiwi, 43, was killed, and Gaza emergency services said 11 people were killed by Israeli strikes on Saturday.',
  'The escalation also has a Gulf dimension. Debris from a missile intercepted over Riyadh killed two women and wounded 24 people, Saudi authorities said, after the Saudi-led coalition reported intercepting a Houthi ballistic missile fired towards the kingdom\'s centre. The coalition said on Friday it had also destroyed a Houthi drone launched towards the Riyadh region.',
  'For Lebanon, the question is whether Hezbollah responds. The group has avoided a full-scale retaliation since the June ceasefire despite repeated Israeli strikes, in part because its reconstruction and political position are fragile and because a new government in Israel has signalled a lower tolerance for build-up. A response would risk another round of heavy bombing; silence would weaken its deterrent further.',
  'What to watch: the scale of the funeral on Sunday and any statement from Naim Qassem, whether Hezbollah fires across the border in the coming days, and whether the Lebanese government takes the strike to the UN Security Council as a breach of the ceasefire. The strike also tests how the new Israeli government defines the rules it will enforce in Lebanon, and how far Washington is willing to back them.',
 ],
 sources=[('BBC News','https://www.bbc.com/news/articles/cw5yy4l24873o'),
          ('The Guardian','https://www.theguardian.com/world/2026/dec/26/israel-hits-military-target-near-beirut-in-worst-breach-of-june-ceasefire'),
          ('Al Jazeera','https://www.aljazeera.com/news/2026/12/27/israel-says-hezbollahs-chief-of-staff-targeted-in-strike-near-beirut'),
          ('Xinhua (Gaza strike and Riyadh missile debris)','http://english.news.cn/20261227/df1a5be5d60f4dce8518bbda7a097dd9/c.html'),
          ('The Straits Times (Riyadh casualties)','https://www.straitstimes.com/world/while-you-were-sleeping-5-stories-you-might-have-missed-dec-27-2026')])

for a in (egy,taiz,hez):
    arts=[x for x in arts if x['slug']!=a['slug']]
arts=[egy,taiz]+[a for a in arts if a['lang']=='ar']+[hez]+[a for a in arts if a['lang']=='en']
for lang in ('ar','en'):
    for i,a in enumerate([x for x in arts if x['lang']==lang]): a['rank']=i
json.dump(arts,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('total',len(arts))
