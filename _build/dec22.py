# 22 Dec 2026 batch: gold -55 + pound strongest in 2 weeks (AR), Russia hits Zaporizhzhia bridge (AR), North Korea nuclear plenary (EN)
import json, os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'articles.json')
arts=json.load(open(P,encoding='utf-8'))
PUB='2026-12-22T07:30:00+02:00'
def art(**kw):
    a=dict(date_iso='2026-12-22',pub_iso=PUB,mod_iso=PUB,twin=None,rank=0)
    a.update(kw); return a

gold=art(
 slug='gold-dollar-dec22',lang='ar',cat='أسعار الذهب',
 title='الذهب يهبط 55 جنيهًا للعيار 21 إلى 5735 والجنيه يقوى 16 قرشًا إلى 53.87',
 desc='هبط سعر الذهب في مصر في تعاملات الثلاثاء 22 ديسمبر 2026 نحو 55 جنيهًا، ليصل عيار 21 إلى 5735 جنيهًا للبيع و5695 جنيهًا للشراء، بحسب جدول «مصراوي»، في وقت قوي فيه الجنيه 16 قرشًا إلى 53.87 جنيهًا للدولار، مع هبوط المعدن عالميًا قرب أدنى مستوى في ثلاثة أسابيع.',
 date_display='22 ديسمبر 2026',
 paras=[
  'هبط سعر الذهب في مصر في تعاملات الثلاثاء 22 ديسمبر 2026 نحو 55 جنيهًا في الجرام، ليصل عيار 21 إلى 5735 جنيهًا للبيع و5695 جنيهًا للشراء، بحسب جدول «مصراوي» المحدَّث في السابعة و32 دقيقة صباحًا، وهو أدنى مستوى للعيار منذ أوائل ديسمبر.',
  'وسجل عيار 24 نحو 6555 جنيهًا للبيع و6510 جنيهات للشراء بتراجع 60 جنيهًا، وعيار 18 نحو 4915 جنيهًا للبيع و4880 جنيهًا للشراء بتراجع 50 جنيهًا، وعيار 14 نحو 3825 جنيهًا للبيع و3795 جنيهًا للشراء، وعيار 10 نحو 2730 جنيهًا للبيع و2715 جنيهًا للشراء. وتراجع الجنيه الذهب 440 جنيهًا إلى 45,880 جنيهًا للبيع و45,560 جنيهًا للشراء.',
  'وفي سوق الصرف، قوي الجنيه 16 قرشًا أمام الدولار في البنك الأهلي المصري، ليصل إلى 53.87 جنيهًا للشراء و53.97 جنيهًا للبيع، بحسب قناة «صدى البلد». والحركة جاءت على يومين: من 54.10 السبت إلى 54.03 الأحد ثم 53.87 اليوم، أي أن الجنيه استعاد نحو 23 قرشًا منذ بداية الأسبوع.',
  'الضعف المزدوج يفسر الهبوط الكبير في سعر الذهب محليًا: المعدن نزل عالميًا، والجنيه قوي، والعاملان يعملان في نفس الاتجاه على السعر بالجنيه. من 5790 جنيهًا للعيار 21 أمس إلى 5735 اليوم، أي 55 جنيهًا في يوم واحد.',
  'عالميًا، هبط الذهب 0.1% إلى 3614.83 دولارًا للأونصة في تعاملات آسيا، بعد أن لامس أدنى مستوى له منذ 2 ديسمبر، وتراجعت عقود فبراير 0.1% إلى 3631.70 دولارًا، بحسب «سي إن بي سي». والسبب المباشر: عائد سندات الخزانة الأميركية لأجل عشر سنوات تجاوز 5% مجددًا.',
  'وتضاعف الضغط من توقعات الفائدة: الرهان على رفع في يناير بلغ 85% بحسب أداة FedWatch، بعد أن رفع الفيدرالي الفائدة ربع نقطة إلى نطاق 4.00-4.25% في 9 ديسمبر. ويقول توني سيدج، رئيس «كريتيكال ميتالز»: «السوق يسعّر إلى حد كبير رفعًا في يناير ورفعًا آخر على الأقل بعده، وهذا يبقي عوائد السندات مرتفعة ويرفع تكلفة الفرصة البديلة لحيازة المعدن الذي لا يدر عائدًا».',
  'وعلى مستوى العام، الذهب في طريقه إلى أكبر هبوط سنوي منذ 2013، بخسارة تتجاوز 16% منذ بداية 2026، مع رفع البنوك المركزية للفائدة لمواجهة تضخم غذته الحرب في الشرق الأوسط.',
  'وبحساب سعر الجرام عيار 21 من الأونصة عند 3614.83 دولارًا وسعر صرف 53.87 جنيهًا، يكون السعر النظري نحو 5478 جنيهًا قبل المصنعية، أي أن السوق يتداول أعلى منه بنحو 257 جنيهًا، أو 4.7%. والحساب تقديري (3614.83 × 53.87 ÷ 31.1035 × 0.875) ومن إعدادنا وليس سعرًا رسميًا. والأسعار لا تشمل المصنعية التي تتراوح بين 100 و150 جنيهًا وتختلف من تاجر لآخر.',
 ],
 sources=[('مصراوي (أسعار الذهب)','https://www.masrawy.com/gold'),
          ('صدى البلد (الدولار)','https://elbaladtv.net/currency'),
          ('CNBC (الذهب والعوائد)','https://www.cnbc.com/2026/12/22/gold-price-today-federal-reserve-metals.html'),
          ('FX Recap (أدنى مستوى منذ 2 ديسمبر)','https://fxrecap.com/forex-news/gold/gold-3626-as-10-year-yield-tops-5-percent')])

ukr=art(
 slug='ukraine-bridge-dec22',lang='ar',cat='عالمي',
 title='روسيا تعلن ضرب جسر في زابوريجيا وسفينة شحن في ميناء تشورنومورسك',
 desc='قالت وزارة الدفاع الروسية إن قواتها ضربت جسرًا في مدينة زابوريجيا جنوب أوكرانيا، وسفينة شحن في ميناء تشورنومورسك على البحر الأسود، وسفينة أخرى في طريقها إلى الميناء، في وقت تقول كييف إنها استعادت 100 كيلومتر مربع في دونباس.',
 date_display='22 ديسمبر 2026',
 paras=[
  'قالت وزارة الدفاع الروسية إن قواتها ضربت جسرًا في مدينة زابوريجيا جنوب أوكرانيا، وسفينة شحن في ميناء تشورنومورسك على البحر الأسود، وسفينة أخرى كانت في طريقها إلى الميناء، ضمن أهداف أخرى، بحسب ما نقلته وكالات الأنباء الروسية ورويترز يوم الثلاثاء 22 ديسمبر 2026.',
  'ولم تصدر السلطات الأوكرانية حتى صباح الثلاثاء بيانًا مفصّلًا عن حجم الأضرار أو الضحايا، ولم يتسنَّ التحقق من الأثر الفعلي للضربات من مصدر مستقل، والأنباء المتاحة حتى الآن من الجانب الروسي فقط.',
  'واستهداف الجسور جزء من نمط متكرر في الحرب: قطع خطوط الإمداد واللوجستيات إلى الجبهات. وفي زابوريجيا، تعرضت المدينة لضربات متكررة خلال الأسبوعين الماضيين، بينها هجوم ليلي في 17 ديسمبر أوقع قتيلًا وأكثر من 20 مصابًا، بينهم طفلان، بحسب السلطات المحلية.',
  'وفي المقابل، قالت هيئة الأركان الأوكرانية إن قواتها استعادت نحو 100 كيلومتر مربع من الأراضي في شرق دونباس خلال عملية حديثة، بحسب إحاطة صحيفة «الجارديان» عن الحرب الثلاثاء. ولم يصدر تأكيد روسي لهذا الرقم.',
  'واستهداف ميناء تشورنومورسك مهم لأنه أحد أكبر مرافئ الحبوب الأوكرانية وأحد مسارات التصدير البحرية بعد انهيار اتفاق الحبوب. وأي ضربة على الميناء أو السفن ترفع أقساط التأمين على الشحن وتزيد تكلفة تصدير الحبوب، وهو ما يمس أسعار القمح عالميًا.',
  'والحرب على البحر الأسود أثرت مباشرة على مصر في السنوات الأخيرة بصفتها أحد أكبر مستوردي القمح في العالم، إذ تعتمد على مزيج من القمح الروسي والأوكراني والروماني، وأي اضطراب في الشحن يظهر أولًا في فاتورة الاستيراد ثم في سعر الخبز المدعوم.',
  'ويتابع السوق أيضًا ما إذا كانت الضربات على البنية التحتية ستتصاعد قبل نهاية العام، مع استمرار الجمود الدبلوماسي وتبادل الاتهامات حول المسؤولية عن تعطيل أي مسار تفاوضي.',
 ],
 sources=[('رويترز عبر إنترناتسيونالي','https://www.internazionale.it/ultime-notizie-reuters/2026/12/22/russia-hits-bridge-in-ukraine-s-zaporizhzhia-cargo-ships-defence-ministry-says'),
          ('The Straits Times','https://www.straitstimes.com/world/europe/russia-hits-bridge-in-ukraines-zaporizhzhia-cargo-ships-defence-ministry-says'),
          ('The Guardian (إحاطة الحرب)','https://www.theguardian.com/world/2026/dec/22/all')])

nk=art(
 slug='nkorea-nuclear-dec22',lang='en',cat='World',
 title='North Korea adopts "additional decisive measures" to expand its nuclear forces, Kim says',
 desc='North Korean leader Kim Jong Un said the ruling Workers\' Party had adopted additional decisive measures to strengthen the country\'s nuclear posture and called for expanding its nuclear forces, state media reported on 22 December 2026.',
 date_display='22 December 2026',
 paras=[
  'North Korean leader Kim Jong Un said his country has taken "additional decisive measures" to intensify its "national nuclear posture" and called for a further expansion of its nuclear forces, state media reported on Tuesday 22 December 2026.',
  'Kim made the remarks in a speech to the enlarged plenary meeting of the Central Committee of the ruling Workers\' Party of Korea, a year-end gathering where the country usually sets its policy direction for the coming year, according to Yonhap and Kyodo News.',
  'The Korean Central News Agency did not publish the details of the measures, and the reports described them as unspecified "decisive" steps, leaving open whether they involve new weapons testing, a change in doctrine, or an organisational step.',
  'Kim also vowed to resist outside attempts to undermine the country\'s "strategic position" as a nuclear weapons state and outlined policy goals for 2027, the Associated Press reported.',
  'The plenary comes amid heightened tension over Japan\'s recent deployment of long-range supersonic missiles on its northern island of Hokkaido. Pyongyang has warned that Japanese locations hosting long-range weapons could become priority targets, while Tokyo says the deployment is defensive.',
  'North Korea has tested missiles repeatedly this year and has rejected calls to return to denuclearisation talks, insisting on recognition as a nuclear state. The party meeting is being watched for signals on whether a seventh nuclear test or a new intercontinental missile test is being prepared.',
  'South Korea\'s military said it was monitoring the North closely and had not detected unusual activity, according to Yonhap, though analysts note that major party meetings have historically preceded weapons tests by weeks or months.',
  'The meeting is expected to continue for several days, with further reports likely on economic policy, the budget and the composition of the leadership.',
 ],
 sources=[('Yonhap','https://en.yna.co.kr/view/AEN20261222003700315'),
          ('AP','https://apnews.com/article/north-korea-kim-nuclear-yearend-meeting-9f565f3c2aea5b6afb7648d56a424b61'),
          ('Kyodo News','https://english.kyodonews.net/articles/-/95239'),
          ('Anadolu Agency','https://www.aa.com.tr/en/asia-pacific/north-korea-has-taken-additional-decisive-measures-to-bolster-its-nuclear-posture-kim/4166695')])

for a in (gold,ukr,nk):
    arts=[x for x in arts if x['slug']!=a['slug']]
arts=[gold,ukr]+[a for a in arts if a['lang']=='ar']+[nk]+[a for a in arts if a['lang']=='en']
for lang in ('ar','en'):
    for i,a in enumerate([x for x in arts if x['lang']==lang]): a['rank']=i
json.dump(arts,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('total',len(arts))
