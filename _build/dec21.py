# 21 Dec 2026 batch: gold -10 / pound -7 piasters (AR), oil up on Houthi attacks (AR), Malaysia BN quits (EN)
import json, os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'articles.json')
arts=json.load(open(P,encoding='utf-8'))
PUB='2026-12-21T07:30:00+02:00'
def art(**kw):
    a=dict(date_iso='2026-12-21',pub_iso=PUB,mod_iso=PUB,twin=None,rank=0)
    a.update(kw); return a

gold=art(
 slug='gold-dollar-dec21',lang='ar',cat='أسعار الذهب',
 title='الذهب يهبط 10 جنيهات للعيار 21 إلى 5790 والدولار يتراجع 7 قروش إلى 54.03',
 desc='هبط سعر الذهب في مصر في تعاملات الإثنين 21 ديسمبر 2026 نحو 10 جنيهات، ليصل عيار 21 إلى 5790 جنيهًا للبيع و5750 جنيهًا للشراء، بحسب جدول «مصراوي»، مع تراجع الدولار 7 قروش إلى 54.03 جنيهًا للشراء قبل بيانات التضخم الأميركية.',
 date_display='21 ديسمبر 2026',
 paras=[
  'هبط سعر الذهب في مصر في تعاملات الإثنين 21 ديسمبر 2026 نحو 10 جنيهات في الجرام، ليصل عيار 21 إلى 5790 جنيهًا للبيع و5750 جنيهًا للشراء، بحسب جدول «مصراوي» المحدَّث في السادسة و30 دقيقة صباحًا، ليواصل الهبوط الهادئ لليوم الثالث.',
  'وسجل عيار 24 نحو 6615 جنيهًا للبيع و6570 جنيهًا للشراء بتراجع 15 جنيهًا، وعيار 18 نحو 4965 جنيهًا للبيع و4930 جنيهًا للشراء بتراجع 5 جنيهات، وعيار 14 نحو 3860 جنيهًا للبيع و3835 جنيهًا للشراء، وعيار 10 نحو 2755 جنيهًا للبيع و2740 جنيهًا للشراء. وتراجع الجنيه الذهب 80 جنيهًا إلى 46,320 جنيهًا للبيع و46,000 جنيه للشراء.',
  'وفي سوق الصرف، تراجع الدولار في البنك الأهلي المصري 7 قروش إلى 54.03 جنيهًا للشراء و54.13 جنيهًا للبيع، بحسب قناة «صدى البلد»، بعد ثلاثة أيام من الثبات عند 54.10. وبهذا يعود الجنيه إلى مستوى لم يسجله منذ منتصف الأسبوع الماضي.',
  'عالميًا، ارتفع الذهب في بداية تعاملات آسيا 0.6% إلى 3677.09 دولارًا للأونصة، ثم تخلى عن معظم المكسب واقترب من 3665 دولارًا، بحسب «فينيميز» و«ثإيدج»، مع تراجع طفيف للدولار مقابل العملات الرئيسية واستمرار ضغط توقعات رفع الفائدة.',
  'ويترقب السوق بيانات التضخم الأميركية (PCE) هذا الأسبوع، وهي المقياس المفضل للاحتياطي الفيدرالي. وتشير أداة FedWatch إلى رهان بنسبة 84% على رفع الفائدة في يناير، وأي رقم تضخم أعلى من المتوقع سيدعم هذا الرهان ويضغط على المعدن مجددًا.',
  'محليًا، هدوء الأسعار لا يعني رخصها: عيار 21 فقد نحو 120 جنيهًا من 5910 جنيهات في 13 ديسمبر إلى 5790 اليوم، أي 2% في أسبوع، بينما تحرك الدولار في النطاق نفسه تقريبًا، فمعظم الحركة جاءت من السعر العالمي لا من سعر الصرف.',
  'وبحساب سعر الجرام عيار 21 من الأونصة عند 3677.09 دولارًا وسعر صرف 54.03 جنيهًا، يكون السعر النظري نحو 5590 جنيهًا قبل المصنعية، أي أن السوق يتداول أعلى منه بنحو 200 جنيه، أو 3.6%. والحساب تقديري (3677.09 × 54.03 ÷ 31.1035 × 0.875) ومن إعدادنا وليس سعرًا رسميًا.',
  'والأسعار المعلنة لا تشمل المصنعية التي تتراوح بين 100 و150 جنيهًا في الجرام وتختلف من تاجر لآخر، لذا يُستحسن تأكيد السعر النهائي مع المحل قبل أي معاملة.',
 ],
 sources=[('مصراوي (أسعار الذهب)','https://www.masrawy.com/gold'),
          ('صدى البلد (الدولار)','https://elbaladtv.net/currency'),
          ('Finimize (الذهب العالمي)','https://finimize.com/content/gold-rebounded-as-traders-waited-for-us-pce-data'),
          ('FXStreet (تخلي الذهب عن مكاسبه)','https://www.fxstreet.com/news/gold-surrenders-modest-gains-as-fed-rate-hike-bets-outweigh-softer-usd-and-cap-upside-202612210444')])

oil=art(
 slug='oil-houthi-dec21',lang='ar',cat='اقتصاد',
 title='النفط يواصل الصعود: برنت عند 90.50 دولارًا مع تصاعد هجمات الحوثيين على منشآت الطاقة',
 desc='ارتفع خام برنت 0.53% إلى 90.50 دولارًا للبرميل في التعاملات الآسيوية الإثنين 21 ديسمبر 2026، بعد أسبوع ربح فيه 6%، مع تصاعد هجمات الحوثيين على منشآت الطاقة في السعودية واستمرار التوتر في مضيق هرمز.',
 date_display='21 ديسمبر 2026',
 paras=[
  'ارتفع خام برنت 48 سنتًا أو 0.53% إلى 90.50 دولارًا للبرميل في التعاملات الآسيوية المبكرة يوم الإثنين 21 ديسمبر 2026، وصعد خام غرب تكساس الوسيط لتسليم فبراير 50 سنتًا أو 0.62% إلى 81.19 دولارًا، بحسب «سي إن بي سي» ورويترز.',
  'ويأتي الارتفاع بعد أسبوع ربح فيه برنت 6%، وهو أول مكسب أسبوعي في ثلاثة أسابيع، وربح فيه غرب تكساس أكثر من 5%، بعد تصاعد هجمات إيران على الناقلات في الشرق الأوسط وهجمات الحوثيين على السعودية.',
  'وقال محللون إن القلق الآن مزدوج: مضيق هرمز من ناحية، والبحر الأحمر من ناحية أخرى. ونقلت رويترز عن موكيش ساهديف، كبير محللي النفط في «إكس أناليستس»: «مغادرات هرمز ما زالت متقلبة وأقل من المستويات الجيدة التي شهدناها في أكتوبر ونوفمبر. الهجمات في البحر الأحمر وهرمز وأوكرانيا وروسيا تتصاعد. وسحب مخزونات الخام الأميركية يضيف إلى النبرة الصعودية».',
  'وكانت الأسعار قد لامست أدنى مستوى في أربعة أشهر في بداية الأسبوع الماضي عند 82.61 دولارًا لبرنت، بسبب توقعات تخمة المعروض في 2027، قبل أن تعكس الهجمات الاتجاه.',
  'ويتابع السوق ما إذا كانت الهجمات ستؤثر فعليًا على التدفقات أم ستبقى علاوة مخاطر فقط. بيانات سابقة أشارت إلى أن صادرات المنطقة ما زالت قريبة من مستويات ما قبل الحرب، وأن الصادرات الإيرانية البحرية شبه متوقفة، ما يعني أن السعر يتحرك على التوقعات أكثر من النقص الفعلي.',
  'وبالنسبة لمصر، فإن استمرار برنت فوق 90 دولارًا يرفع فاتورة استيراد المنتجات البترولية ويدخل في حسابات لجنة التسعير المحلية، لكن الأثر لا يظهر فورًا لأن اللجنة تعتمد على متوسط فترة سابقة، وأي زيادة تصل إلى المستهلك متأخرة بأسابيع.',
  'ويتحدد اتجاه الأسبوع المقبل بعاملين: تصعيد أو تهدئة في البحر الأحمر وهرمز، وبيانات الطلب الآسيوي التي جاءت ضعيفة في الأسابيع الأخيرة، إضافة إلى قرار منظمة أوبك بلس المقبل بشأن الإنتاج.',
  'يُذكر أن أسعار النفط تؤثر مباشرة في أسعار الوقود المحلي وتكلفة النقل والشحن، وهي من أهم بنود التضخم في مصر إلى جانب الغذاء وسعر الصرف.',
 ],
 sources=[('CNBC (النفط الإثنين)','https://www.cnbc.com/2026/12/21/oil-price-today-wti-brent-hormuz.html'),
          ('The Business Times (استمرار الصعود)','https://www.businesstimes.com.sg/companies-markets/energy-commodities/oil-extends-advance-iran-steps-tanker-attacks-mideast'),
          ('OGN (هجمات الحوثيين)','https://ognnews.com/ArticleTA/491573/oil-prices-rise-as-gulf-attacks-heighten-supply-fears'),
          ('The Hindu BusinessLine (أسعار العقود)','https://www.thehindubusinessline.com/markets/commodities/crude-oil-price-today-brent-futures-gain-amid-rising-security-threat-in-strait-of-hormuz/article71840052.ece')])

mal=art(
 slug='malaysia-bn-dec21',lang='en',cat='World',
 title='Malaysia\'s BN coalition quits Anwar\'s unity government, all its ministers to resign',
 desc='Malaysia\'s Barisan Nasional coalition withdrew support for Prime Minister Anwar Ibrahim on 21 December 2026, saying it had lost confidence in his leadership, and announced that all its ministers and deputy ministers would resign.',
 date_display='21 December 2026',
 paras=[
  'Malaysia\'s Barisan Nasional (BN) coalition withdrew its support for Prime Minister Anwar Ibrahim\'s unity government on Monday 21 December 2026, saying it had lost confidence in his leadership, in the biggest blow to the ruling alliance since it took office.',
  'Deputy Prime Minister and BN chairman Ahmad Zahid Hamidi said all of the coalition\'s ministers and deputy ministers had decided to resign from their posts jointly, according to CNA and the Associated Press.',
  'The move came just days after Anwar said last Thursday, without naming any party, that there had been a "back-door" attempt to topple his government, and after months of friction inside the coalition over policy and power-sharing.',
  'A mass resignation of BN ministers would leave Anwar heading a minority administration unless he can bring in new partners or reshuffle the cabinet, and analysts said it could push Malaysia towards an early general election.',
  'The withdrawal does not automatically remove Anwar as prime minister: under Malaysia\'s constitution he keeps office as long as he can show he commands the confidence of a majority in parliament, and the king has a role in deciding what happens next if that is in doubt.',
  'BN, dominated by the United Malays National Organisation (UMNO), was a junior partner in the unity government formed after the 2022 election produced a hung parliament. Its departure reshapes a coalition that had been held together largely by the need to keep UMNO\'s rivals out of power.',
  'Markets will watch the ringgit and Malaysian bonds at the open, and investors will look for signals on whether the government can still pass a budget and keep its subsidy and fiscal plans on track.',
  'Anwar\'s office had not issued a detailed response by Monday morning, and it was not immediately clear whether he would seek to replace the departing ministers from within his remaining coalition partners or call for a vote.',
 ],
 sources=[('CNA','https://www.channelnewsasia.com/asia/malaysia-barisan-nasional-umno-quits-pm-anwar-unity-government-6728701'),
          ('AP','https://apnews.com/article/malaysia-anwar-partner-withdraw-0808ff89a3b66483c08d2ddfe1ddcb8c'),
          ('Malay Mail','https://www.malaymail.com/news/malaysia/2026/12/21/bn-pulls-plug-on-anwars-unity-government-zahid-announces-mass-cabinet-resignations/247946'),
          ('Al Jazeera','https://www.aljazeera.com/news/2026/12/21/key-political-coalition-pulls-support-for-malaysia-pm-anwar-ibrahim')])

for a in (gold,oil,mal):
    arts=[x for x in arts if x['slug']!=a['slug']]
arts=[gold,oil]+[a for a in arts if a['lang']=='ar']+[mal]+[a for a in arts if a['lang']=='en']
for lang in ('ar','en'):
    for i,a in enumerate([x for x in arts if x['lang']==lang]): a['rank']=i
json.dump(arts,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('total',len(arts))
