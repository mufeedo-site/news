# 23 Dec 2026 batch: gold -100 / pound stronger (AR), Yemen camp strike + oil (AR), Kyiv ballistic attack (EN)
import json, os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'articles.json')
arts=json.load(open(P,encoding='utf-8'))
PUB='2026-12-23T07:30:00+02:00'
def art(**kw):
    a=dict(date_iso='2026-12-23',pub_iso=PUB,mod_iso=PUB,twin=None,rank=0)
    a.update(kw); return a

gold=art(
 slug='gold-dollar-dec23',lang='ar',cat='أسعار الذهب',
 title='الذهب يهبط 100 جنيه للعيار 21 إلى 5635 والجنيه يواصل القوة عند 53.77',
 desc='هبط سعر الذهب في مصر في تعاملات الأربعاء 23 ديسمبر 2026 نحو 100 جنيه، ليصل عيار 21 إلى 5635 جنيهًا للبيع و5605 جنيهات للشراء، بحسب جدول «مصراوي»، مع هبوط المعدن عالميًا إلى أدنى مستوى منذ 27 نوفمبر وتراجع الدولار 10 قروش إلى 53.77.',
 date_display='23 ديسمبر 2026',
 paras=[
  'هبط سعر الذهب في مصر في تعاملات الأربعاء 23 ديسمبر 2026 نحو 100 جنيه في الجرام، ليصل عيار 21 إلى 5635 جنيهًا للبيع و5605 جنيهات للشراء، بحسب جدول «مصراوي» المحدَّث في الخامسة و33 دقيقة صباحًا، وهو أكبر هبوط يومي منذ بداية الشهر.',
  'وسجل عيار 24 نحو 6440 جنيهًا للبيع و6405 جنيهات للشراء بتراجع 115 جنيهًا، وعيار 18 نحو 4830 جنيهًا للبيع و4805 جنيهات للشراء بتراجع 85 جنيهًا، وعيار 14 نحو 3755 جنيهًا للبيع و3735 جنيهًا للشراء، وعيار 10 نحو 2685 جنيهًا للبيع و2670 جنيهًا للشراء. وتراجع الجنيه الذهب 800 جنيه إلى 45,080 جنيهًا للبيع و44,840 جنيهًا للشراء.',
  'وفي سوق الصرف، واصل الجنيه قوته: تراجع الدولار 10 قروش في البنك الأهلي المصري إلى 53.77 جنيهًا للشراء و53.87 جنيهًا للبيع، بحسب قناة «صدى البلد». والحركة على أربعة أيام متتالية: 54.10 السبت، 54.03 الأحد، 53.87 الثلاثاء، 53.77 اليوم، أي 33 قرشًا في أربعة أيام.',
  'عالميًا، استقر الذهب عند 3602.99 دولارًا للأونصة في تعاملات آسيا، بعد أن هبط الثلاثاء إلى أدنى مستوى له منذ 27 نوفمبر، وصعدت عقود فبراير 0.3% إلى 3617.20 دولارًا، بحسب «سي إن بي سي».',
  'والسوق في حالة ترقب لبيانات التضخم الأميركية (PCE) التي تصدر اليوم في الواحدة والنصف بتوقيت جرينتش. وقال باس كويجمان، رئيس «DHF Capital»: «توقعات الفائدة الأميركية تبقى المصدر الرئيسي للضغط. المشاركون في السوق قد يبقون حذرين حتى تعطي بيانات التضخم إشارة أوضح عن الخطوة المقبلة للفيدرالي… الذهب قد يبدأ 2027 تحت ضغط، والتضخم هو ما سيحدد إن كانت الأوضاع تتحسن لاحقًا في العام».',
  'وتبلغ احتمالات رفع الفائدة في يناير 83% بحسب أداة FedWatch، ما يعني أن أي رقم تضخم أعلى من المتوقع سيؤكد الرفع ويزيد الضغط على المعدن، بينما رقم أضعف قد يمنح الذهب ارتدادة قصيرة.',
  'محليًا، الهبوط الكبير ليس بسبب المعدن وحده: الجنيه قوي 33 قرشًا في أربعة أيام، وكل قرش يخفض سعر الجرام. من 5790 جنيهًا للعيار 21 يوم 21 ديسمبر إلى 5635 اليوم، أي 155 جنيهًا في يومين، وهي أكبر حركة أسبوعية في ديسمبر حتى الآن.',
  'وبحساب سعر الجرام عيار 21 من الأونصة عند 3602.99 دولارًا وسعر صرف 53.77 جنيهًا، يكون السعر النظري نحو 5450 جنيهًا قبل المصنعية، أي أن السوق يتداول أعلى منه بنحو 185 جنيهًا، أو 3.4%. والحساب تقديري (3602.99 × 53.77 ÷ 31.1035 × 0.875) ومن إعدادنا وليس سعرًا رسميًا. والأسعار لا تشمل المصنعية التي تتراوح بين 100 و150 جنيهًا وتختلف من تاجر لآخر.',
 ],
 sources=[('مصراوي (أسعار الذهب)','https://www.masrawy.com/gold'),
          ('صدى البلد (الدولار)','https://elbaladtv.net/currency'),
          ('CNBC (الذهب وبيانات PCE)','https://www.cnbc.com/2026/12/23/gold-price-today-federal-reserve-metals.html'),
          ('The Hindu BusinessLine (أدنى مستوى منذ 27 نوفمبر)','https://www.thehindubusinessline.com/markets/gold/gold-muted-as-markets-await-us-inflation-data/article71847715.ece')])

yemen=art(
 slug='yemen-saudi-dec23',lang='ar',cat='عالمي',
 title='الحوثيون: ضربة سعودية على مخيم نازحين قرب صنعاء تقتل 19 بينهم 12 طفلًا والنفط يتجاوز 93 دولارًا',
 desc='قالت جماعة الحوثي في اليمن إن ضربة جوية للتحالف بقيادة السعودية على مخيم للنازحين من أقلية «المهمشين» خارج صنعاء قتلت 19 شخصًا على الأقل بينهم 12 طفلًا و3 نساء، وأصابت العشرات، فيما ارتفع النفط فوق 93 دولارًا بعد هجمات حوثية على منشآت طاقة سعودية.',
 date_display='23 ديسمبر 2026',
 paras=[
  'قالت جماعة الحوثي في اليمن إن ضربة جوية للتحالف بقيادة السعودية على مخيم للنازحين خارج العاصمة صنعاء قتلت 19 شخصًا على الأقل وأصابت العشرات ليل الثلاثاء 22 ديسمبر 2026، بحسب وكالة «أسوشيتد برس» و«الجارديان» وناشطين يمنيين.',
  'وقال المتحدث باسم الحوثيين إن القتلى بينهم 12 طفلًا و3 نساء ومسنّة، وكلهم من أفراد أقلية «المهمشين»  الذين يعيشون في مخيمات على أطراف صنعاء. والمخيم المستهدف يُعرف باسم «أحفاد بلال» في منطقة الخميس بمديرية بني الحارث.',
  'وأفادت وكالة الأنباء اليمنية التابعة للحوثيين بأن حصيلة الإصابات والقتلى ارتفعت إلى 54، وهو رقم لم يتم التحقق منه من مصدر مستقل. ولم يصدر تعليق سعودي فوري على الاتهام، والحكومة اليمنية المعترف بها دوليًا لم تعلق بدورها.',
  'وردّ الحوثيون بإعلان هجمات على منشآت طاقة سعودية، وقالوا إنها «رد على المجزرة»، وهو ما دفع أسعار النفط للصعود فوق 93 دولارًا لبرنت في التعاملات المسائية، بحسب «الجارديان».',
  'والتصعيد يأتي بعد أسابيع من تصاعد القتال بين السعودية والحوثيين منذ أن سيطرت الجماعة على مناطق استراتيجية على ساحل البحر الأحمر في سبتمبر، وتقدمت نحو مضيق باب المندب، أحد أهم ممرات الشحن العالمية للنفط الخليجي.',
  'وهذه ليست المرة الأولى التي يضرب فيها التحالف مخيمات نازحين: تقارير الأمم المتحدة وثقت حوادث مشابهة في السنوات الماضية، وتقول الجماعة إن المخيمات تُستهدف بسبب قربها من مواقع عسكرية، بينما تؤكد الأمم المتحدة أن النازحين مدنيون.',
  'وبالنسبة لمصر، التصعيد في البحر الأحمر وباب المندب يعني عودة المخاطر على حركة الملاحة في الممر الذي تمر منه سفن التجارة بين آسيا وأوروبا، وهو ما قد يرفع تكاليف الشحن والتأمين ويؤثر على إيرادات قناة السويس إذا تحولت السفن إلى طريق الرجاء الصالح.',
  'ويترقب السوق رد الفعل السعودي على الهجمات، وما إذا كان التصعيد سيبقى محدودًا أم سيتحول إلى مواجهة أوسع تعيد رسم أسعار النفط قبل نهاية العام.',
 ],
 sources=[('The Guardian','https://www.theguardian.com/world/2026/dec/23/yemens-houthis-blame-saudi-strike-oil-prices-rise'),
          ('NHK World','https://www3.nhk.or.jp/nhkworld/news/20261223de96064/'),
          ('UrduPoint (تفاصيل الضحايا)','https://www.urdupoint.com/en/world/houthis-claim-19-killed-saudi-strike-yemen-2318404.html'),
          ('RTHK','https://news.rthk.hk/rthk/en/component/k2/1882514-20261223.htm?spTabChangeable=0')])

kyiv=art(
 slug='kyiv-missiles-dec23',lang='en',cat='World',
 title='Russian ballistic missiles hit Kyiv, killing one and cutting power and heat',
 desc='Russia attacked Kyiv with more than 15 ballistic missiles in about 10 minutes late on 22 December 2026, killing one person, injuring at least 14 and damaging infrastructure, homes and a school as temperatures stay near freezing.',
 date_display='23 December 2026',
 paras=[
  'Russia attacked Kyiv with ballistic missiles late on Tuesday 22 December 2026, killing one person and injuring at least 14, and damaging energy infrastructure, residential buildings and a school, Ukrainian officials said.',
  'More than 15 missiles were fired at the capital within about 10 minutes, according to Ukrainian media, in one of the most intense ballistic barrages on Kyiv in recent weeks. Fires broke out in three districts and debris fell on a school yard.',
  'Kyiv mayor Vitali Klitschko said parts of the city lost electricity, heating and water supplies as a result of the strikes, with repair crews working through the night in near-freezing temperatures.',
  'The Ukrainian Air Force reported the attack came in waves, with air-raid alerts across the capital and the surrounding region. Officials said emergency services were still working at several sites on Wednesday morning.',
  'The strike came as Ukrainian President Volodymyr Zelenskiy said Ukraine had used its first domestically produced ballistic missile in a strike on Russia, describing the result as "100% effective". He did not give the target or the range of the weapon.',
  'Separately, the International Monetary Fund warned that Ukraine\'s debt levels are "unsustainable" despite a new $1.6 billion disbursement, and said the country\'s economic outlook has worsened because of intensified Russian attacks on energy infrastructure.',
  'Russia\'s defence ministry said its forces had hit a bridge in Zaporizhzhia and cargo ships at the Black Sea port of Chornomorsk, in a continued campaign against Ukrainian logistics and export routes.',
  'Both sides are pressing for advantage before winter deepens and before any renewed diplomatic push, with no talks currently under way that either side describes as substantive.',
 ],
 sources=[('LB.ua','https://en.lb.ua/news/2026/12/23/55800_russian_ballistic_missile_attack.html'),
          ('APA','https://en.apa.az/europe/russia-launches-ballistic-missile-attack-on-kyiv-casualties-reported-543875'),
          ('Hromadske','https://hromadske.ua/viyna/276400-kyyiv-pid-atakoiu-balistyky-u-tryokh-rayonakh-ye-pozezi-ulamky-vpaly-na-terytoriiu-shkoly'),
          ('The Guardian (إحاطة الحرب)','https://www.theguardian.com/world/2026/dec/23/all')])

for a in (gold,yemen,kyiv):
    arts=[x for x in arts if x['slug']!=a['slug']]
arts=[gold,yemen]+[a for a in arts if a['lang']=='ar']+[kyiv]+[a for a in arts if a['lang']=='en']
for lang in ('ar','en'):
    for i,a in enumerate([x for x in arts if x['lang']==lang]): a['rank']=i
json.dump(arts,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('total',len(arts))
