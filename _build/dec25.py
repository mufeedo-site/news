# 25 Dec 2026 batch: gold week close + why outlets differ (AR), US chip export law (AR), truce day 2 (EN)
import json, os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'articles.json')
arts=json.load(open(P,encoding='utf-8'))
PUB='2026-12-25T07:45:00+02:00'
def art(**kw):
    a=dict(date_iso='2026-12-25',pub_iso=PUB,mod_iso=PUB,twin=None,rank=0)
    a.update(kw); return a

gold=art(
 slug='gold-dollar-dec25',lang='ar',cat='أسعار الذهب',
 title='الذهب يخسر 180 جنيهًا في أسبوع والعيار 21 يغلق عند 5620.. لماذا تختلف الأسعار بين المواقع؟',
 desc='أغلق الذهب في مصر الأسبوع عند 5620 جنيهًا للعيار 21 للبيع بهامش هبوط 10 جنيهات عن الخميس و180 جنيهًا عن الجمعة الماضية، بينما استقر الدولار عند 53.83 جنيهًا في البنك الأهلي، والأونصة العالمية عند نحو 3637 دولارًا.',
 date_display='25 ديسمبر 2026',
 paras=[
  'استقر سعر الذهب في مصر صباح الجمعة 25 ديسمبر 2026 قرب أدنى مستوياته في ثلاثة أسابيع، مسجلًا عيار 21 نحو 5620 جنيهًا للبيع و5590 جنيهًا للشراء، بتراجع 10 جنيهات عن ختام تعاملات الخميس، بحسب جدول «مصراوي» المحدَّث في السادسة و38 دقيقة.',
  'وسجل عيار 24 نحو 6425 جنيهًا للبيع و6390 جنيهًا للشراء بتراجع 10 جنيهات، وعيار 18 نحو 4815 جنيهًا للبيع و4790 جنيهًا للشراء بتراجع 10 جنيهات، وعيار 14 نحو 3745 جنيهًا للبيع و3725 جنيهًا للشراء بتراجع 10 جنيهات، وعيار 10 نحو 2675 جنيهًا للبيع و2665 جنيهًا للشراء. وتراجع الجنيه الذهب 80 جنيهًا إلى 44,960 جنيهًا للبيع و44,720 جنيهًا للشراء.',
  'وعلى مستوى الأسبوع، السعر يروي قصة أوضح من حركة يوم واحد: عيار 21 كان 5800 جنيه للبيع يوم 20 ديسمبر، ثم 5790 يوم 21، و5735 يوم 22، و5635 يوم 23، و5630 يوم 24، و5620 اليوم. أي 180 جنيهًا في خمس جلسات، وهي أكبر خسارة أسبوعية للعيار 21 منذ بداية الشهر.',
  'والمفارقة أن الأونصة العالمية لم تهبط بنفس النسبة. فالسعر العالمي كان نحو 3658 دولارًا في إغلاق الجمعة الماضية، وهو اليوم عند نحو 3637 دولارًا، أي تراجع أقل من 1%. الفارق كله تقريبًا جاء من الجنيه ومن انضغاط العلاوة المحلية: الدولار في البنك الأهلي نزل من 54.10 جنيهًا يوم 19 ديسمبر إلى 53.83 جنيهًا اليوم، أي 27 قرشًا، وكل قرش في سعر الصرف يخصم من سعر الجرام.',
  'وفي سوق الصرف، سجل الدولار في البنك الأهلي المصري 53.83 جنيهًا للشراء و53.93 جنيهًا للبيع، دون تغيير عن ختام الخميس، بحسب «صدى البلد» في السادسة و55 دقيقة. وكان الدولار 53.85 يومي 23 و24، و53.77 يوم 22، و53.87 يوم 21، و54.03 يوم 20، و54.10 يوم 19. والبنك المركزي كان قد سجل 53.8472 جنيهًا للشراء و53.9863 جنيهًا للبيع في آخر تحديث رسمي يوم الخميس، والبنوك مغلقة اليوم الجمعة.',
  'أما السعر العالمي، فسجلت المعاملات الفورية نحو 3637 دولارًا للأونصة عند منتصف ليل الخميس، بحسب «المصري اليوم»، بعد جلسة خميس متقلبة انتهت على هبوط بعد أن ارتد المعدن صباحًا إلى 3647 دولارًا. وكانت بيانات التضخم الأميركية (PCE) قد أظهرت ارتفاعًا 3.8% سنويًا في نوفمبر، والأساسي 3.4%، ما رفع احتمالات رفع الفائدة في يناير إلى 85% وضغط على المعدن في نهاية الجلسة.',
  'وهنا نقطة عملية تهم كل من يتابع أسعار الذهب: الأرقام المنشورة اليوم في المواقع المصرية مختلفة، وليست كلها خطأ. «مصراوي» ينشر 5620 جنيهًا للبيع و5590 للشراء، و«اليوم السابع» ينشر 5605 جنيهات، و«المصري اليوم» ينشر 5620 جنيهًا نقلًا عن الشعبة العامة للذهب والمجوهرات مع تغير يومي +15 جنيهًا. الفروق سببها ثلاثة أشياء: هل الرقم سعر بيع للتاجر أم سعر شراء من الجمهور، وتوقيت التحديث (بين السادسة والثامنة صباحًا)، وهل المصدر شعبة تجار أم جدول سوق مفتوح.',
  'ولذلك الطريقة الصحيحة للمقارنة هي تثبيت مصدر واحد ومقارنة الرقم بسعر البيع في نفس المصدر، ثم إضافة المصنعية التي تتراوح بين 100 و150 جنيهًا في الجرام وتختلف من محل لآخر ومن قطعة لأخرى. الرقم في الجدول ليس ما ستدفعه في المحل، وليس ما ستحصل عليه عند البيع.',
  'وبحساب السعر النظري من الأونصة العالمية وسعر الصرف: 3637 × 53.93 ÷ 31.1035 × 0.875 = نحو 5518 جنيهًا، أي أن السوق عند 5620 يتداول أعلى من السعر النظري بنحو 102 جنيه، أو 1.8%. والحساب تقديري ومن إعدادنا وليس سعرًا رسميًا، ويعتمد على معامل نقاء 0.875 للعيار 21.',
  'والمقارنة مع الأسبوع الماضي تكشف الانضغاط: العلاوة كانت نحو 232 جنيهًا (4.2%) يوم 20 ديسمبر حين كان العيار 21 عند 5800، واليوم 102 جنيه فقط. أي أن التجار خفضوا هامش التحوط مع هبوط المعدن وثبات سعر الصرف نسبيًا، وهو ما يفسر لماذا هبطت الأسعار المحلية أسرع من العالمية.',
  'وللمشتري في نهاية الأسبوع: السوق الآن أقرب إلى السعر النظري مما كان عليه قبل أسبوع، لكنه ما زال أعلى منه بنحو 2%. وأي ارتداد عالمي فوق 3650 دولارًا مع استقرار الدولار سيدفع السعر المحلي للأعلى سريعًا لأن الهامش الحالي ضيق.',
 ],
 sources=[('مصراوي (أسعار الذهب)','https://www.masrawy.com/gold'),
          ('صدى البلد (سعر الدولار)','https://elbaladtv.net/currency'),
          ('اليوم السابع (أسعار الصاغة)','https://www.youm7.com/story/2026/12/25/%D8%A8%D8%B9%D8%AF-%D8%AE%D8%B3%D8%A7%D8%A6%D8%B1-%D8%A7%D9%84%D8%AE%D9%85%D9%8A%D8%B3-%D9%83%D9%85-%D8%B3%D8%AC%D9%84-%D8%B9%D9%8A%D8%A7%D8%B1-21-%D9%88%D8%A7%D9%84%D8%AC%D9%86%D9%8A%D9%87-%D8%A7%D9%84%D8%B0%D9%87%D8%A8-%D8%A8%D8%B9%D8%AF/7667745'),
          ('المصري اليوم (الشعبة العامة والأونصة)','https://www.almasryalyoum.com/news/details/4447884')])

chips=art(
 slug='chips-bill-dec25',lang='ar',cat='تكنولوجيا',
 title='ترامب سيوقّع قانونًا جديدًا لقيود تصدير الرقائق: طبقتان من الشرائح و«التفاصيل بيد الرئيس»',
 desc='قال الرئيس الأميركي دونالد ترامب إنه سيوقّع قانون تحديث ضوابط التصدير الذي أقره الكونجرس بالإجماع، وهو يقسم شرائح الذكاء الاصطناعي إلى طبقتين ويقيّد بيع الأقوى منها لشركات داخل الصين، بينما حذرت بكين من تداعيات على سلاسل الإمداد.',
 date_display='25 ديسمبر 2026',
 paras=[
  'قال الرئيس الأميركي دونالد ترامب، الخميس 24 ديسمبر 2026، إنه سيوقّع قانون «تحديث ضوابط التصدير» الذي أقره الكونجرس بالإجماع، وهو تشريع يعيد رسم قواعد بيع شرائح الحوسبة المتقدمة للصين ودول أخرى، ويضع قيودًا على تأجير القدرات الحسابية عبر السحابة.',
  'وقال ترامب في تصريحات من مقر إقامته في مار-أ-لاجو: «سأوقّعه… لكن كثيرًا من التفاصيل متروكة للرئيس. نريد حماية شرائحنا المتقدمة، لكن الشرائح الأخرى نريد بيعها، نريد بيعها في كل العالم». وأضاف في مقابلة مع شبكة «إن بي سي»: «أعتقد أنه قانون يمكن أن يسبب مشاكل كثيرة، لكني سأوقّعه. لن أستخدم حق النقض».',
  'وكان مجلس النواب قد أقر القانون الاثنين الماضي بالإجماع بعد إقرار مجلس الشيوخ له الأحد، وهو حزمة من ثلاثة مشروعات قوانين تتعلق بالرقائق، وتمنح الكونجرس رقابة أوسع على قرارات تصدير الشرائح. وتقول «ذا هيل» إن التشريع جاء كردّ على طريقة تعامل الإدارة مع ملف التصدير، في ظل تحقيق وجدل حول وصول شرائح إنفيديا المتقدمة إلى الصين.',
  'آلية العمل الجديدة تقوم على تقسيم الشرائح إلى طبقتين حسب معايير أداء يحددها القانون نفسه: طبقة «مقيّدة» وتشمل شرائح إنفيديا المتقدمة من طراز بلاكويل، وطبقة «مشمولة» وتشمل شرائح أقدم مثل إتش 200. ووزارة التجارة الأميركية مُنعت من إصدار تراخيص تصدير الشرائح المقيّدة لشركات داخل الصين، ويمكنها إصدار تراخيص للشرائح المشمولة بعد إخطار الكونجرس بـ15 يومًا.',
  'ويشمل القانون عناصر أخرى: تشديد القيود على الشركات الصينية التي تستأجر شرائح أميركية متقدمة عبر مزودي الخدمات السحابية بدلًا من شرائها، وإلزام وزارة التجارة بتتبع كل شرائح مراكز بيانات الذكاء الاصطناعي المتقدمة التي تُشحن إلى أي دولة أجنبية، وإلزام الحكومة بتحديد الجهات الأجنبية التي تحاول نسخ النماذج الأميركية للذكاء الاصطناعي على نطاق صناعي.',
  'والقانون لا يمر بسلام. فقد قال ترامب لصحيفة «وول ستريت جورنال» قبل إقراره إن القانون «قد يدفع أسعار أسهم هذه الشركات للهبوط بشكل كبير، وهذا ليس جيدًا لنا لأننا نصنع الرقائق»، وأضاف في رسالة نصية للصحيفة أنه قد يضر الاقتصاد و«قد يسبب حربًا تجارية واسعة، وأسوأ من ذلك». وانتقدت شركات أشباه الموصلات التشريع، وكذلك الاتحاد الأوروبي واليابان، بحسب «ذا هيل».',
  'وردّت الصين بلهجة حادة. وقالت وزارة الخارجية الصينية في بيان على منصة إكس، الخميس: «تشريع الرقائق الذي أقره المشرعون الأميركيون ابتعاد خطير عن التفاهم المشترك بين الرئيسين وعن الترتيبات المتفق عليها في المشاورات الاقتصادية والتجارية». وأضافت أن القانون «سيقوّض بشكل خطير النظام الاقتصادي والتجاري الدولي، وسيزعزع سلاسل الإنتاج والإمداد العالمية لأشباه الموصلات، ويعطّل التعاون العالمي في الذكاء الاصطناعي»، وأنه «لا أحد، ولا حتى الولايات المتحدة نفسها، سيستفيد من خطوة رجعية كهذه».',
  'وفي اليوم نفسه، أعلنت الإدارة الأميركية تمديد الهدنة التجارية مع الصين ستة أشهر إضافية، من 10 يناير إلى 10 يوليو، وقال ترامب إن الجانبين اتفقا على تجنب المزيد من التصعيد مع «زيادات إيجابية» في بعض البنود. أي أن واشنطن تفاوض على الرسوم باليد اليمنى وتشدّد قيود الرقائق باليد اليسرى في الأسبوع نفسه.',
  'لماذا يهم هذا المنطقة؟ لأن القانون يحوّل قرار من يحصل على أي شريحة إلى قرار سياسي يملكه الرئيس الأميركي، وليس قرارًا تجاريًا لشركة. الدول التي تبني مراكز بيانات للذكاء الاصطناعي، ومنها دول الخليج ومصر في مشروعاتها الرقمية، ستحتاج تراخيص وتتبعًا لكل شريحة متقدمة تدخل أراضيها، وهو ما قد يبطئ المشروعات ويرفع كلفتها، أو يفتح بابًا للتفاوض السياسي مقابل الحصول على القدرات الحسابية.',
  'وعمليًا، الشرائح المقيّدة مثل بلاكويل هي أساس تدريب النماذج الكبيرة، بينما تُستخدم الشرائح المشمولة مثل إتش 200 في التشغيل والاستدلال. أي أن القانون يترك الباب مفتوحًا لتوريد قدرات التشغيل مع إغلاق باب تدريب النماذج المتقدمة داخل الصين، وهي معادلة تحاول واشنطن من خلالها إبقاء الصين متأخرة جيلًا في القدرة الحسابية دون قطع التجارة تمامًا.',
  'ما يستحق المتابعة: صيغة التوقيع النهائية، وما إذا كان ترامب سيستخدم «مرونة الرئيس» لتوسيع أو تضييق قائمة الشرائح المشمولة، وردّ بكين العملي على القانون، وما إذا كانت الهدنة التجارية الممددة ستصمد حتى يوليو مع تطبيق القيود الجديدة على الشرائح.',
 ],
 sources=[('AP (تصريحات ترامب)','https://apnews.com/article/trump-china-ai-chip-controls-congress-315ba62255081296ea4ecfecb404d7b1'),
          ('ABC News (تفاصيل الطبقتين)','https://abcnews.com/Politics/trump-hell-sign-chip-export-control-bill-congress/story?id=139175009'),
          ('The Hill (ردّ الصين وتمديد الهدنة التجارية)','https://thehill.com/homenews/administration/6301568-trump-to-sign-chip-export-legislation/'),
          ('The Straits Times (إعلان عدم استخدام حق النقض)','https://www.straitstimes.com/world/while-you-were-sleeping-5-stories-you-might-have-missed-dec-25-2026')])

truce=art(
 slug='truce-day2-dec25',lang='en',cat='World',
 title='Christmas truce mostly holds on its second day as Moscow rebuffs calls to extend it',
 desc='The US-brokered 48-hour truce between Russia and Ukraine appeared to hold through Christmas Day despite mutual accusations of violations, with Putin saying Russia had received no request to extend it before it expires on Friday night.',
 date_display='25 December 2026',
 paras=[
  'The 48-hour Christmas truce between Russia and Ukraine appeared to be largely holding on Christmas Day, despite both sides accusing each other of violations along the front line, as the pause is due to expire at 23:01 GMT on Friday.',
  'Ukrainian President Volodymyr Zelensky said on Thursday that "the situation remains calm in most sectors of the front line", adding that "as of now, no Russian missile strikes, use of aerial bombs, or massive drone attacks have been recorded since the start of the day", while also reporting violations by Russian forces. Vladimir Putin said: "There are some minor violations, but they are of no significant consequence. We shall see what happens next. As of now, it is being observed by both sides."',
  'Both sides reported incidents during the first day. Ukrainian officials said Russian shelling continued in border areas and in parts of the east, while Russian-installed authorities in occupied regions reported Ukrainian drone and artillery attacks. Neither side published a consolidated list of incidents, and the claims could not be independently verified.',
  'The truce, brokered by the United States, followed one of the heaviest Russian barrages of recent months. A missile and drone attack late on Tuesday and through Wednesday killed at least 17 people, according to AP, while Ukrainian officials put the toll at 20 or more. The strikes damaged the Kyiv offices of the International Committee of the Red Cross and forced authorities to close a key bridge in the capital.',
  'In Kyiv, residents used the relative calm to walk through the city centre despite continued power outages. On the front line in the Zaporizhzhia region, Ukrainian soldiers gathered for a Christmas Eve meal and described the pause as a "breath of fresh air", saying the absence of guided bombs and Shahed drones let them sleep in warm conditions rather than shelters.',
  'Zelensky and European leaders have called for the ceasefires to be extended across the whole holiday period. Putin, asked about the proposal, said Russia had not received "other requests" to extend it, according to Russian news agencies, leaving the arrangement to lapse on Friday night as planned.',
  'Under the terms agreed in the talks, a ceasefire monitoring mechanism is already operating under US European Command, with Ukrainian and Russian representatives taking part. David Arakhamia, head of Ukraine\'s ruling Servant of the People faction, said on Telegram that the US side would monitor the situation and prepare reports several times a day, and that the group includes representatives of Ukraine\'s HUR military intelligence and Russia\'s GRU.',
  'US President Donald Trump welcomed the pause, saying it was "a great thing. They haven\'t been there in a long time", and that "everybody\'s happy with the cease-fire". He has said he hopes to build on it with the New Year and Orthodox Christmas truces that both sides have committed to.',
  'Two more 48-hour windows are scheduled: one over the New Year, from 31 December, and one over Orthodox Christmas. Reports differ slightly on the exact dates of the second window, with RFE/RL giving 31 December to 1 January and Russia\'s defence ministry, via Xinhua, giving 31 December to 2 January; the third is listed as 6-7 January by RFE/RL and 6-8 January by the Russian ministry.',
  'The holiday truces carry no commitment beyond their windows, and there has been no progress in US-led talks toward a permanent end to the war. Putin has hardened his territorial and political demands, and Trump\'s relationship with Zelensky has been strained since the G20 summit this month.',
  'What to watch: whether the truce survives its final hours on Friday, whether the New Year window is honoured, and whether the prisoner exchange both sides have signalled goes ahead in the coming days. A serious incident before Friday night would test how much either side wants the arrangement to continue into January.',
 ],
 sources=[('AFP','https://www.afp.com/en/ukraine-and-russia-say-christmas-truce-holds-despite-violations-0'),
          ('AP','https://apnews.com/article/russia-ukraine-war-ceasefire-trump-e3b92129ffc2db9cc4e56f2ef914c482'),
          ('The Guardian (briefing)','https://www.theguardian.com/world/2026/dec/25/ukraine-war-briefing-russia-has-received-no-other-truce-requests-putin-says-as-first-ceasefire-appears-to-hold'),
          ('RFE/RL (monitoring mechanism, truce windows)','https://www.rferl.org/a/ukraine-russia--putin-zelenskyy-ceasefire-christmas-kyiv/33927380.html')])

for a in (gold,chips,truce):
    arts=[x for x in arts if x['slug']!=a['slug']]
arts=[gold,chips]+[a for a in arts if a['lang']=='ar']+[truce]+[a for a in arts if a['lang']=='en']
for lang in ('ar','en'):
    for i,a in enumerate([x for x in arts if x['lang']==lang]): a['rank']=i
json.dump(arts,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('total',len(arts))
