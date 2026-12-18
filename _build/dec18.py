# 18 Dec 2026 batch: gold+dollar+CBE hold (AR), Chinakuri toll 33 (AR), Hormuz tankers (EN)
import json, os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'articles.json')
arts=json.load(open(P,encoding='utf-8'))
PUB='2026-12-18T07:30:00+02:00'
def art(**kw):
    a=dict(date_iso='2026-12-18',pub_iso=PUB,mod_iso=PUB,twin=None,rank=0)
    a.update(kw); return a

gold=art(
 slug='gold-dollar-dec18',lang='ar',cat='أسعار الذهب',
 title='الذهب يرتفع 25 جنيهًا للعيار 21 إلى 5845 والدولار يستقر عند 54.10 بعد تثبيت المركزي للفائدة',
 desc='ارتفع سعر الذهب في مصر في تعاملات الجمعة 18 ديسمبر 2026 نحو 25 جنيهًا، ليصل عيار 21 إلى 5845 جنيهًا للبيع و5805 جنيهات للشراء، بحسب جدول «مصراوي»، مع استقرار الدولار عند 54.10 جنيهًا للشراء بعد أن أبقت لجنة السياسة النقدية الفائدة دون تغيير.',
 date_display='18 ديسمبر 2026',
 paras=[
  'ارتفع سعر الذهب في مصر في تعاملات الجمعة 18 ديسمبر 2026 نحو 25 جنيهًا في الجرام، ليصل عيار 21 إلى 5845 جنيهًا للبيع و5805 جنيهات للشراء، بحسب جدول «مصراوي» المحدَّث في الرابعة و23 دقيقة صباحًا، بعد هبوط 40 جنيهًا أمس الخميس.',
  'وسجل عيار 24 نحو 6680 جنيهًا للبيع و6635 جنيهًا للشراء بارتفاع 30 جنيهًا، وعيار 18 نحو 5010 جنيهات للبيع و4975 جنيهًا للشراء بارتفاع 20 جنيهًا، وعيار 14 نحو 3895 جنيهًا للبيع و3870 جنيهًا للشراء، وعيار 10 نحو 2785 جنيهًا للبيع و2765 جنيهًا للشراء. وصعد الجنيه الذهب 200 جنيه إلى 46,760 جنيهًا للبيع و46,440 جنيهًا للشراء.',
  'وفي سوق الصرف، استقر الدولار في البنك الأهلي المصري عند 54.10 جنيهًا للشراء و54.20 جنيهًا للبيع، دون تغيير عن إغلاق أمس، بحسب قناة «صدى البلد». وبهذا يكون الجنيه فقد نحو 17 قرشًا أمام الدولار خلال الأسبوع: من 53.95 جنيهًا الأحد إلى 54.27 الإثنين، ثم 54.19 الثلاثاء و54.15 الأربعاء و54.10 الخميس والجمعة.',
  'وجاء الاستقرار بعد قرار لجنة السياسة النقدية بالبنك المركزي المصري أمس الخميس الإبقاء على أسعار الفائدة دون تغيير في آخر اجتماعات 2026: عائد الإيداع لليلة واحدة عند 20%، وعائد الإقراض عند 21%، وسعر العملية الرئيسية عند 20.5%، وسعر الخصم عند 20.5%، بحسب بيان البنك المركزي.',
  'وقال المركزي في بيانه إن القرار يعكس تقييم اللجنة لبيانات التضخم الأخيرة في ظل عدم يقين يحيط بتوقعاته، مشيرًا إلى أن النمو المحلي تسارع قليلًا إلى 4.9% في الربع الثالث من 2026 من 4.7% في الربع السابق. وأبقى البنك على الفائدة رغم رفع أسعار الوقود محليًا في الأيام الماضية، وهو ما يراه محللون ضغطًا صاعدًا على التضخم في الأشهر المقبلة.',
  'عالميًا، تراجعت الأونصة 0.3% إلى 3682.86 دولارًا في تعاملات سنغافورة صباح الجمعة، متجهة إلى ثاني هبوط أسبوعي على التوالي، بحسب «سي إن بي سي». وهبطت العقود الأميركية لتسليم فبراير 0.9% إلى 3701 دولارًا. وكان المعدن قد لامس أدنى مستوى في أسبوعين الأربعاء.',
  'والسبب في الضغط على الذهب توقعات رفع الفائدة الأميركية: قالت رئيسة بنك الاحتياطي في كليفلاند بيث هاماك الخميس إنها تتوقع مزيدًا من الرفع، ويتسع الرهان على رفع في يناير إلى 84% بحسب أداة FedWatch. وتراجعت إعانات البطالة الأميركية إلى قرب أدنى مستوى في 57 عامًا، ما يدعم توقعات أقوى لسوق العمل. وينتظر السوق بيانات التضخم (PCE) الأسبوع المقبل.',
  'وبحساب سعر الجرام عيار 21 من الأونصة عند 3682.86 دولارًا وسعر صرف 54.10 جنيهًا، يكون السعر النظري نحو 5605 جنيهات قبل المصنعية، أي أن السوق يتداول أعلى منه بنحو 240 جنيهًا، أو 4.3%. والحساب تقديري (3682.86 × 54.10 ÷ 31.1035 × 0.875) ومن إعدادنا وليس سعرًا رسميًا، والأسعار المعلنة لا تشمل المصنعية التي تتراوح بين 100 و150 جنيهًا وتختلف من تاجر لآخر.',
 ],
 sources=[('مصراوي (أسعار الذهب)','https://www.masrawy.com/gold'),
          ('صدى البلد (الدولار)','https://elbaladtv.net/currency'),
          ('البنك المركزي المصري — بيان لجنة السياسة النقدية 17 ديسمبر 2026','https://www.cbe.org.eg/en/news-publications/news/2026/12/17/15/57/mpc-press-release-17-december-2026'),
          ('CNBC (الذهب العالمي)','https://www.cnbc.com/2026/12/18/gold-price-today-federal-reserve-metals.html'),
          ('تليجراف مصر (قرار الفائدة)','https://www.egypttelegraph.com/news/306417')])

mine=art(
 slug='chinakuri-mine-dec18',lang='ar',cat='عالمي',
 title='حصيلة منجم تشيناكوري ترتفع إلى 33 قتيلًا و29 عاملًا ما زالوا محاصرين تحت الأرض',
 desc='ارتفعت حصيلة انفجار منجم تشيناكوري رقم 3 في ولاية البنغال الغربية الهندية إلى 33 قتيلًا بعد تحديد مواقع 15 جثة أخرى تحت الأرض الخميس 17 ديسمبر 2026، بينما ما زال نحو 29 عاملًا محاصرين لأكثر من 80 ساعة.',
 date_display='18 ديسمبر 2026',
 paras=[
  'ارتفعت حصيلة انفجار منجم تشيناكوري رقم 3 للفحم في منطقة كولتي بولاية البنغال الغربية الهندية إلى 33 قتيلًا، بعد أن حددت فرق الإنقاذ مواقع 15 جثة أخرى تحت الأرض يوم الخميس 17 ديسمبر 2026، بحسب وكالة أسوشيتد برس والشركة المشغلة.',
  'وقال ساتيش جها، رئيس مجلس إدارة شركة «إيسترن كولفيلدز» الحكومية المالكة للمنجم، إن الجثث الـ15 الجديدة «تم تحديد موقعها» لكن لم يتم انتشالها بعد، وإن إخراجها سيستغرق وقتًا بسبب الغاز السام والأنقاض وارتفاع الحرارة داخل الأنفاق.',
  'وكانت الحصيلة 18 قتيلًا حتى الأربعاء، بعد انتشال 17 جثة على دفعتين ليل الثلاثاء والأربعاء، إضافة إلى عامل توفي في الانفجار الذي وقع صباح الأحد 13 ديسمبر. وبذلك تصبح الحصيلة 33، وهو ثالث أخطر حادث منجم في الهند خلال العقد الأخير.',
  'وما زال نحو 29 عاملًا محاصرين داخل المنجم لأكثر من 80 ساعة، وفق قناة «NDTV»، مع استمرار العمل لليوم الخامس على التوالي. وتواصل خمس فرق إنقاذ العمل تحت الأرض، وتبلغ نسبة السيطرة على الغاز السام نحو 60% بحسب الشرطة.',
  'وقالت عائلات الضحايا للصحافة الهندية إن سجلات الورديات لا تتطابق مع أسماء من كانوا داخل المنجم لحظة الانفجار، وهو ما يثير تساؤلات عن العدد الحقيقي للمفقودين. وطالبت العائلات بنشر كشف رسمي كامل بأسماء العاملين في الوردية.',
  'وكانت تقارير أولية قد ذكرت أن تسرب غاز وأدخنة سبقت الانفجار، وأن عمالًا اشتكوا من سوء التهوية داخل منجم يعمل منذ عقود. وتقول «بيزنس ستاندرد» إن خمس فرق إنقاذ تعمل الآن في مواقع مختلفة، وإن اختبارات الحمض النووي جارية لتحديد هوية الضحايا.',
  'ويعيد الحادث إلى الواجهة ملف سلامة العمال في مناجم الفحم الحكومية في الهند، أكبر منتج للفحم في العالم من حيث الحجم بعد الصين، حيث تعمل مناجم قديمة بأنظمة تهوية وإنذار لم تُحدَّث منذ سنوات.',
  'وتعهدت حكومة الولاية بتحقيق كامل وتعويضات لأسر الضحايا، بينما طالبت نقابات العمال بمراجعة إجراءات السلامة في كل مناجم الشركة قبل استئناف العمل في المنجم المنكوب.',
 ],
 sources=[('أسوشيتد برس','https://apnews.com/article/india-coal-mine-workers-trapped-west-bengal-caad8496470761ed5377c892d8fa0ab6'),
          ('NDTV','https://www.ndtv.com/india-news/bengal-asansol-coal-mine-blast-deaths-rise-to-33-after-15-more-bodies-found-in-chinakuri-29-workers-still-feared-trapped-12476305'),
          ('Business Standard','https://www.business-standard.com/india-news/bengal-chinakuri-coal-mine-blast-death-toll-rises-to-33-126121700537_1.html'),
          ('The Indian Express','https://indianexpress.com/article/cities/kolkata/bengal-mine-blast-15-more-bodies-found-death-toll-rises-11009600/')])

hormuz=art(
 slug='hormuz-tankers-dec18',lang='en',cat='World',
 title='Four tankers hit mines and exploded in the Strait of Hormuz, Iran\'s Revolutionary Guards say',
 desc='Four tankers struck mines and exploded while trying to navigate the Strait of Hormuz, Iran\'s Revolutionary Guards said on 17-18 December 2026, in what Tehran calls a new phase of managing the waterway that carries a fifth of the world\'s oil.',
 date_display='18 December 2026',
 paras=[
  'Four tankers hit mines and exploded while attempting to navigate the Strait of Hormuz, Iran\'s Islamic Revolutionary Guard Corps said, according to the state news agency, in an escalation that directly targets the world\'s most important oil chokepoint.',
  'The Guards said two oil tankers struck naval mines and caught fire in the eastern Strait of Hormuz and north of the Omani port of Khasab on Thursday, bringing the day\'s total to four vessels, according to Iran International and the IRGC\'s own naval statement.',
  'Reuters reported on Thursday that Iran described the two tankers as having hit mines "during oil transfers" as part of a new phase in how Tehran manages the strait. The Guards did not give details on casualties or the nationality of the crews.',
  'The incidents come days after a ship from the United Arab Emirates was attacked in the Strait of Hormuz off the coast of Oman, and after months of heightened tension over shipping in the waterway.',
  'The Strait of Hormuz is the narrow channel between Iran and Oman through which about a fifth of global oil consumption passes, making any sustained disruption there a direct threat to oil prices and to import-dependent economies, Egypt among them.',
  'Iran has repeatedly said it controls security in the strait and has warned it would respond to what it calls hostile acts. Gulf shipping officials have in turn warned that insurance premiums for tankers transiting the strait are rising.',
  'So far no major producer or shipper has announced a halt to transits, and it was not immediately clear whether the four vessels were damaged beyond repair or whether the mines were newly laid.',
  'The Guards\' statement has not been independently verified, and shipping authorities in Oman and the UAE have not commented publicly on the specific incidents described.',
 ],
 sources=[('DAWN / AFP','https://www.dawn.com/news/2052086/irans-guards-say-four-tankers-exploded-after-hitting-mines-in-hormuz'),
          ('Reuters','https://www.reuters.com/3fec1b0a85a0/world/iran-says-two-tankers-hit-mines-during-oil-transfers-part-new-hormuz-management-2026-12-17/'),
          ('Iran International','https://www.iranintl.com/en/202612175890'),
          ('The Daily Star / AFP','https://www.thedailystar.net/news/world/news/irans-guards-say-four-tankers-exploded-after-hitting-mines-hormuz-4363866')])

for a in (gold,mine,hormuz):
    arts=[x for x in arts if x['slug']!=a['slug']]
arts=[gold,mine]+[a for a in arts if a['lang']=='ar']+[hormuz]+[a for a in arts if a['lang']=='en']
for lang in ('ar','en'):
    for i,a in enumerate([x for x in arts if x['lang']==lang]): a['rank']=i
json.dump(arts,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('total',len(arts))
