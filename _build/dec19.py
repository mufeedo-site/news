# 19 Dec 2026 batch: gold weekly fall + stable pound (AR), Hormuz oil week (AR), Chinakuri 42 dead (EN)
import json, os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'articles.json')
arts=json.load(open(P,encoding='utf-8'))
PUB='2026-12-19T07:30:00+02:00'
def art(**kw):
    a=dict(date_iso='2026-12-19',pub_iso=PUB,mod_iso=PUB,twin=None,rank=0)
    a.update(kw); return a

gold=art(
 slug='gold-dollar-dec19',lang='ar',cat='أسعار الذهب',
 title='الذهب يهبط 35 جنيهًا للعيار 21 إلى 5810 والدولار يثبت عند 54.10 لليوم الثالث',
 desc='هبط سعر الذهب في مصر في تعاملات السبت 19 ديسمبر 2026 نحو 35 جنيهًا، ليصل عيار 21 إلى 5810 جنيهات للبيع و5770 جنيهًا للشراء، بحسب جدول «مصراوي»، في أسبوع خسر فيه المعدن عالميًا 2.16% مع صعود عوائد السندات الأميركية.',
 date_display='19 ديسمبر 2026',
 paras=[
  'هبط سعر الذهب في مصر في تعاملات السبت 19 ديسمبر 2026 نحو 35 جنيهًا في الجرام، ليصل عيار 21 إلى 5810 جنيهات للبيع و5770 جنيهًا للشراء، بحسب جدول «مصراوي» المحدَّث في الرابعة و25 دقيقة صباحًا.',
  'وسجل عيار 24 نحو 6640 جنيهًا للبيع و6595 جنيهًا للشراء بتراجع 40 جنيهًا، وعيار 18 نحو 4980 جنيهًا للبيع و4945 جنيهًا للشراء بتراجع 30 جنيهًا، وعيار 14 نحو 3875 جنيهًا للبيع و3845 جنيهًا للشراء، وعيار 10 نحو 2765 جنيهًا للبيع و2750 جنيهًا للشراء. وتراجع الجنيه الذهب 280 جنيهًا إلى 46,480 جنيهًا للبيع و46,160 جنيهًا للشراء.',
  'وعلى مدار الأسبوع، هبط عيار 21 من 5910 جنيهات الأحد 13 ديسمبر إلى 5810 جنيهات اليوم، أي نحو 100 جنيه في الجرام، مع هبوط المعدن عالميًا. وبلغت خسارة الأونصة 2.16% خلال الأسبوع المنتهي الجمعة، بعد أن افتتحت عند 3738.53 دولارًا وأغلقت عند 3657.88 دولارًا، ولامست أدنى مستوى أسبوعي عند 3613.99 دولارًا، بحسب بيانات «جولد برايس» للتسعير اللحظي.',
  'وفي سوق الصرف، ثبت الدولار في البنك الأهلي المصري عند 54.10 جنيهًا للشراء و54.20 جنيهًا للبيع لليوم الثالث على التوالي، بحسب قناة «صدى البلد». وبهذا يكون الجنيه أنهى الأسبوع عند 54.10 بعد أن بدأه عند 53.95 جنيهًا الأحد، بخسارة نحو 15 قرشًا.',
  'الضغط على الذهب جاء من عوائد السندات الأميركية وتوقعات الفائدة: تصاعدت التوقعات برفع الفائدة الأميركية في يناير إلى 84% بحسب أداة FedWatch، بعد تصريحات لمسؤولي الاحتياطي الفيدرالي هذا الأسبوع أشارت إلى استمرار الحاجة لكبح التضخم. وارتفاع العائد يزيد تكلفة الفرصة البديلة لحيازة المعدن الذي لا يدر عائدًا.',
  'ويترقب السوق الأسبوع المقبل بيانات التضخم الأميركية (PCE)، وهي المؤشر المفضل للفيدرالي، لأن أي مفاجأة صعودية ستدعم توقعات الرفع وتضغط على الذهب أكثر، بينما أي تباطؤ سيعيد المعدن إلى نطاق 3700 دولار.',
  'وبحساب سعر الجرام عيار 21 من الأونصة عند 3657.88 دولارًا وسعر صرف 54.10 جنيهًا، يكون السعر النظري نحو 5568 جنيهًا قبل المصنعية، أي أن السوق يتداول أعلى منه بنحو 242 جنيهًا، أو 4.4%. والحساب تقديري (3657.88 × 54.10 ÷ 31.1035 × 0.875) ومن إعدادنا وليس سعرًا رسميًا.',
  'والأسعار المعلنة لا تشمل المصنعية التي تتراوح بين 100 و150 جنيهًا في الجرام وتختلف من تاجر لآخر، لذا يُستحسن تأكيد السعر النهائي مع المحل قبل أي معاملة.',
 ],
 sources=[('مصراوي (أسعار الذهب)','https://www.masrawy.com/gold'),
          ('صدى البلد (الدولار)','https://elbaladtv.net/currency'),
          ('Goldprice.dev (إغلاق الأسبوع)','https://goldprice.dev/blog/gold-weekly-2026-12-18'),
          ('CNBC (توقعات الفائدة)','https://www.cnbc.com/2026/12/18/gold-price-today-federal-reserve-metals.html')])

oil=art(
 slug='hormuz-oil-dec19',lang='ar',cat='اقتصاد',
 title='النفط يسجل أكبر مكسب أسبوعي في شهرين: برنت يغلق عند 90.01 دولارًا بعد ضرب 8 ناقلات',
 desc='أنهى خام برنت الأسبوع عند 90.01 دولارًا للبرميل بمكسب أسبوعي يتجاوز 6%، بعد أن قالت مصادر أمنية إن إيران ضربت 8 ناقلات نفط يوم الخميس 17 ديسمبر 2026، وهو أعلى عدد في يوم واحد منذ بدء الحرب في فبراير.',
 date_display='19 ديسمبر 2026',
 paras=[
  'أنهى خام برنت تعاملات الجمعة 18 ديسمبر 2026 عند 90.01 دولارًا للبرميل بارتفاع 36 سنتًا أو 0.4%، مسجلًا مكسبًا أسبوعيًا يتجاوز 6%، وهو أكبر مكسب في نحو شهرين، بحسب «بيزنس تايمز» و«سي إن بي سي».',
  'وأنهى خام غرب تكساس الوسيط عند 81.25 دولارًا بتراجع 26 سنتًا أو 0.32%، لكنه ربح أكثر من 5% خلال الأسبوع. وكان برنت قد لامس أدنى مستوى في أربعة أشهر عند 82.61 دولارًا في بداية الأسبوع بسبب مخاوف تخمة المعروض.',
  'المحرك الأساسي هو الهجمات على الناقلات: قالت مصادر أمنية بحرية إن إيران ضربت 8 ناقلات نفط على الأقل في حوادث متفرقة في الشرق الأوسط يوم الخميس، وهو أكبر عدد من الضربات في يوم واحد منذ بدء الحرب الأميركية-الإسرائيلية مع إيران في فبراير. وست من الناقلات الثماني كانت تحمل خامًا، بحسب تحليل بيانات تتبع الحوادث.',
  'وقال الحرس الثوري الإيراني إن أربع ناقلات على الأقل أصابتها ألغام بحرية وانفجرت أثناء محاولتها الإبحار في مضيق هرمز، حسبما نقلت وكالات الأنباء، في حين تحدثت مصادر ملاحية عن ثماني ناقلات في يوم واحد.',
  'لكن أثر الهجمات على التدفقات الفعلية ما زال محدودًا حتى الآن. وقال جيه بي مورجان في مذكرة الجمعة إن صادرات المنطقة من الخام تعمل بنسبة 110% من مستويات ما قبل الحرب، «حتى مع وصول الصادرات الإيرانية البحرية إلى الصفر فعليًا»، وإن أسعار النفط تراجعت مع تراكم الأدلة على استمرار تدفق النفط من الشرق الأوسط.',
  'وقال تيم ووترر، كبير المحللين في KCM Trade: «التراجع الطفيف في أسعار النفط هذا الصباح يبدو تبريدًا طبيعيًا بعد المكاسب الحادة في الجلستين الماضيتين»، مضيفًا أن ارتفاع الهجمات على الناقلات يبقى محركًا أساسيًا للأسعار، لكنه «يضيف علاوة مخاطر جيوسياسية أكثر من كونه تعطيلًا ماديًا للتدفقات عبر مضيق هرمز».',
  'وبالنسبة لمصر، أي ارتفاع مستدام في برنت ينتقل إلى فاتورة الاستيراد وإلى تسعير المنتجات البترولية المحلي، لكن التأثير يظهر متأخرًا لأن لجنة التسعير المحلية تعتمد على متوسط الأسعار خلال فترة سابقة، وأي تعديل ساري يظل مرهونًا بقرار اللجنة لا بسعر يوم واحد.',
  'ويتابع السوق في الأسبوع المقبل مسارين: تصاعد الهجمات أو تهدئتها، وتوقعات تخمة المعروض في 2027 التي تقول وكالات تحليل إنها قد تدفع الأسعار للتراجع إذا استمرت التدفقات، ما يجعل السوق يتأرجح بين علاوة المخاطر وضغط المعروض.',
 ],
 sources=[('The Business Times (إغلاق الجمعة)','https://www.businesstimes.com.sg/companies-markets/energy-commodities/oil-set-weekly-gain-middle-east-tanker-attacks'),
          ('CNBC (النفط والمخاطر)','https://www.cnbc.com/2026/12/18/oil-price-today-wti-brent-hormuz.html'),
          ('Reuters (هجمات هرمز)','https://www.reuters.com/3fec1b0a85a0/world/iran-says-two-tankers-hit-mines-during-oil-transfers-part-new-hormuz-management-2026-12-17/'),
          ('Iran International','https://www.iranintl.com/en/202612175890')])

mine=art(
 slug='chinakuri-mine-dec19',lang='en',cat='World',
 title='Chinakuri mine blast death toll reaches 42 as hopes for survivors fade on day seven',
 desc='The death toll from the Chinakuri coal mine explosion in eastern India rose to 42 on 19 December 2026 as rescuers recovered more bodies, with about 19 workers still missing and rescue teams struggling through toxic gases on the seventh day.',
 date_display='19 December 2026',
 paras=[
  'The death toll from the explosion at the Chinakuri No. 3 coal mine in eastern India rose to 42 on Saturday 19 December 2026, as rescue teams recovered more bodies and hopes of finding survivors faded, nearly a week after the blast.',
  'Rescuers located six more bodies overnight, of which 11 were brought to the surface during the night and early morning, according to The Hindu\'s live coverage and the state broadcaster. Officials said 23 bodies in total had been recovered so far.',
  'About 19 workers remain unaccounted for, according to The Tribune, down from earlier estimates of up to 60 trapped after the explosion on Sunday 13 December at the mine in Paschim Bardhaman district, West Bengal.',
  'Rescue work halted for about 12 hours because of a fault in the mine\'s ventilation fan, The Hindu reported, before teams resumed the final stretch of the tunnel, where lethal gases including methane and carbon monoxide are likely present.',
  'The operation is now on its seventh day and involves multiple teams, including personnel from the National Disaster Response Force. Officials have said the gas and debris make progress slow and dangerous, and that DNA testing is under way to identify the dead.',
  'The mine is operated by Eastern Coalfields Limited, a government-owned company and one of India\'s largest coal producers. The blast is the country\'s deadliest mining accident in years and has renewed scrutiny of safety standards in older state-run mines.',
  'Families of the workers have complained that shift records do not match the names of those who were underground when the explosion happened, complicating efforts to establish how many people were inside.',
  'West Bengal\'s government has promised a full investigation and compensation for the victims\' families, while trade unions have demanded a safety review across the company\'s mines before work resumes at Chinakuri.',
 ],
 sources=[('The Hindu (live)','https://www.thehindu.com/news/national/west-bengal/west-bengal-coal-mine-chinakuri-explosion-asansol-blast-rescue-operations-rising-death-toll-live-updates-december-19-2026/article71833928.ece'),
          ('The Tribune','https://www.tribuneindia.com/news/india/bengal-coal-mine-blast-42-dead-19-miners-still-missing-as-rescue-operation-continues/'),
          ('Economic Times','https://economictimes.indiatimes.com/news/india/chinakuri-mine-blast-death-toll-rises-to-42-as-rescue-operations-enter-day-seven/articleshow/136868486.cms'),
          ('CNA / Reuters','https://www.channelnewsasia.com/asia/india-west-bengal-coal-mine-blast-6726721')])

for a in (gold,oil,mine):
    arts=[x for x in arts if x['slug']!=a['slug']]
arts=[gold,oil]+[a for a in arts if a['lang']=='ar']+[mine]+[a for a in arts if a['lang']=='en']
for lang in ('ar','en'):
    for i,a in enumerate([x for x in arts if x['lang']==lang]): a['rank']=i
json.dump(arts,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('total',len(arts))
