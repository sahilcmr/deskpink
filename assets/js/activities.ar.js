/* Arabic names and everyday search words for the activity list. Loaded after activities.js on the /ar/ pages. */
(() => {
  const G = {
    "Popular": "الأكثر شيوعاً", "Agriculture, forestry and fishing": "الزراعة والحراجة وصيد الأسماك", "Mining and quarrying": "التعدين واستغلال المحاجر",
    "Manufacturing": "الصناعات التحويلية", "Energy, water and waste": "الطاقة والمياه والنفايات", "Construction": "التشييد والبناء", "Trade": "التجارة",
    "Transport and storage": "النقل والتخزين", "Hospitality": "الضيافة", "Information and communication": "المعلومات والاتصالات", "Finance and insurance": "التمويل والتأمين",
    "Real estate": "الأنشطة العقارية", "Professional, scientific and technical": "الأنشطة المهنية والعلمية والتقنية", "Administrative and support services": "الأنشطة الإدارية وخدمات الدعم",
    "Education": "التعليم", "Health and social care": "الصحة والرعاية الاجتماعية", "Arts, entertainment and sport": "الفنون والترفيه والرياضة", "Other services": "خدمات أخرى"
  };
  const N = {
    "Management consultancy": "الاستشارات الإدارية", "Computer programming and IT consultancy": "البرمجة الحاسوبية واستشارات تقنية المعلومات",
    "Advertising and market research": "الإعلان وأبحاث السوق", "Wholesale trade": "تجارة الجملة", "Retail trade and e-commerce": "تجارة التجزئة والتجارة الإلكترونية",
    "Architecture and engineering": "الأنشطة المعمارية والهندسية", "Legal and accounting": "الأنشطة القانونية والمحاسبية",
    "Crop and animal production": "الإنتاج النباتي والحيواني", "Forestry and logging": "الحراجة وقطع الأخشاب", "Fishing and aquaculture": "صيد الأسماك وتربية الأحياء المائية",
    "Coal and lignite mining": "تعدين الفحم واللجنيت", "Crude petroleum and natural gas extraction": "استخراج النفط الخام والغاز الطبيعي", "Metal ore mining": "تعدين خامات المعادن",
    "Other mining and quarrying": "أنشطة التعدين واستغلال المحاجر الأخرى", "Mining support services": "خدمات دعم التعدين",
    "Food products": "المنتجات الغذائية", "Beverages": "المشروبات", "Tobacco products": "منتجات التبغ", "Textiles": "المنسوجات", "Clothing": "الملابس",
    "Leather products": "المنتجات الجلدية", "Wood and cork products": "منتجات الخشب والفلين", "Paper and paper products": "الورق ومنتجاته",
    "Printing and reproduction of recorded media": "الطباعة واستنساخ الوسائط المسجلة", "Coke and refined petroleum products": "فحم الكوك والمنتجات النفطية المكررة",
    "Chemicals and chemical products": "المواد الكيميائية ومنتجاتها", "Pharmaceutical products": "المنتجات الدوائية", "Rubber and plastic products": "منتجات المطاط واللدائن",
    "Glass, ceramics, cement and other mineral products": "الزجاج والخزف والأسمنت والمنتجات المعدنية اللافلزية", "Basic metals": "الفلزات الأساسية",
    "Fabricated metal products": "منتجات المعادن المشكّلة", "Computers, electronics and optical products": "الحواسيب والمنتجات الإلكترونية والبصرية",
    "Electrical equipment": "المعدات الكهربائية", "Machinery and equipment": "الآلات والمعدات", "Motor vehicles and trailers": "المركبات ذات المحركات والمقطورات",
    "Other transport equipment": "معدات النقل الأخرى", "Furniture": "الأثاث", "Other manufacturing": "صناعات تحويلية أخرى", "Repair and installation of machinery": "إصلاح الآلات والمعدات وتركيبها",
    "Electricity, gas and air conditioning supply": "إمدادات الكهرباء والغاز والتكييف", "Water collection, treatment and supply": "جمع المياه ومعالجتها وإمدادها", "Sewerage": "الصرف الصحي",
    "Waste collection, treatment and recycling": "جمع النفايات ومعالجتها وتدويرها", "Remediation and other waste management": "أنشطة المعالجة وإدارة النفايات الأخرى",
    "Construction of buildings": "تشييد المباني", "Civil engineering": "الهندسة المدنية", "Specialised construction work": "أعمال البناء المتخصصة",
    "Sale and repair of motor vehicles": "بيع المركبات وإصلاحها", "Land transport": "النقل البري", "Water transport": "النقل المائي", "Air transport": "النقل الجوي",
    "Warehousing and logistics support": "التخزين وخدمات دعم النقل", "Postal and courier services": "خدمات البريد والتوصيل", "Hotels and accommodation": "الفنادق والإقامة",
    "Restaurants, cafes and catering": "المطاعم والمقاهي وخدمات التموين", "Publishing": "النشر", "Film, video, TV and music production": "إنتاج الأفلام والفيديو والتلفزيون والموسيقى",
    "Broadcasting": "البث الإذاعي والتلفزيوني", "Telecommunications": "الاتصالات", "Information services, data and web portals": "خدمات المعلومات والبيانات والبوابات الإلكترونية",
    "Financial services": "الخدمات المالية", "Insurance and reinsurance": "التأمين وإعادة التأمين", "Financial and insurance support services": "خدمات دعم الأنشطة المالية والتأمين",
    "Real estate activities": "الأنشطة العقارية", "Management consultancy and head offices": "الاستشارات الإدارية والمقار الرئيسية", "Scientific research and development": "البحث والتطوير العلمي",
    "Design, photography, translation and other professional services": "التصميم والتصوير والترجمة والخدمات المهنية الأخرى", "Veterinary activities": "الأنشطة البيطرية",
    "Rental and leasing": "التأجير والتأجير التمويلي", "Recruitment and employment": "الاستقدام والتوظيف", "Travel agencies and tour operators": "وكالات السفر ومنظمو الرحلات",
    "Security services": "الخدمات الأمنية", "Facility management, cleaning and landscaping": "إدارة المرافق والنظافة وتنسيق الحدائق",
    "Office support and other business support services": "خدمات الدعم المكتبي وخدمات دعم الأعمال الأخرى", "Education and training": "التعليم والتدريب", "Health services": "الخدمات الصحية",
    "Residential care": "الرعاية السكنية", "Social work": "الأعمال الاجتماعية", "Creative arts and entertainment": "الفنون الإبداعية والترفيه",
    "Libraries, museums and cultural activities": "المكتبات والمتاحف والأنشطة الثقافية", "Sports, amusement and recreation": "الرياضة والتسلية والترفيه",
    "Membership organisations": "منظمات العضوية", "Repair of computers and household goods": "إصلاح الحواسيب والسلع المنزلية", "Other personal services": "خدمات شخصية أخرى"
  };
  const W = {
    "01": "مزرعة زراعة مواشي نخيل تمور", "03": "سمك اسماك مأكولات بحرية", "06": "نفط غاز بترول", "09": "حقول نفط حفر", "10": "غذاء مصنع مخبز مخابز البان",
    "13": "اقمشة نسيج", "14": "ملابس ازياء عبايات", "18": "طباعة مطبعة", "20": "كيماويات", "21": "دواء ادوية صيدلة", "22": "بلاستيك تغليف", "23": "اسمنت زجاج بلاط سيراميك",
    "25": "حديد تصنيع معادن", "26": "الكترونيات اجهزة", "27": "كهرباء لوحات كابلات", "28": "ماكينات معدات صناعية", "31": "اثاث نجارة", "33": "صيانة صناعية",
    "35": "طاقة كهرباء شمسية", "38": "تدوير نفايات", "41": "مقاولات مقاول عامة بناء", "42": "بنية تحتية طرق", "43": "مقاولات تشطيب ديكور كهرباء سباكة تكييف",
    "45": "سيارات معرض ورشة", "46": "تجارة عامة استيراد تصدير توريد توزيع", "47": "متجر الكتروني تجارة الكترونية بيع بالتجزئة", "49": "نقل شحن",
    "52": "لوجستيات شحن تخليص جمركي مستودعات", "53": "توصيل بريد", "55": "فندق ضيافة", "56": "مطعم مقهى كافيه كوفي عربة طعام تموين مطبخ سحابي",
    "58": "نشر كتب مجلات", "59": "انتاج اعلامي افلام فيديو تصوير استوديو بودكاست", "61": "اتصالات انترنت",
    "62": "برمجة برمجيات تقنية تطبيقات موقع تطوير سحابة امن سيبراني ذكاء اصطناعي", "63": "بيانات استضافة منصة بوابة", "64": "تقنية مالية استثمار تمويل",
    "66": "وساطة تامين مدفوعات", "68": "عقارات وساطة عقارية تأجير املاك", "69": "محاماة قانون تدقيق محاسبة مسك دفاتر ضريبة زكاة",
    "70": "استشارات ادارة استراتيجية قابضة", "71": "هندسة استشارات هندسية معماري مكتب مساحة", "72": "ابحاث مختبر",
    "73": "تسويق دعاية اعلان وكالة علامة تجارية علاقات عامة", "74": "تصميم جرافيك ديكور داخلي ترجمة تصوير", "77": "تأجير سيارات معدات",
    "78": "توظيف استقدام عمالة موارد بشرية", "79": "سياحة سفر رحلات عمرة حج", "80": "حراسة امن", "81": "نظافة صيانة مرافق تنسيق حدائق مكافحة حشرات",
    "82": "خدمات اعمال مركز اتصال فعاليات تنظيم", "85": "تدريب دورات اكاديمية مدرسة تعليم", "86": "عيادة مستشفى مركز طبي اسنان", "90": "فعاليات ترفيه فنون",
    "93": "نادي رياضي لياقة", "95": "اصلاح جوالات حاسبات", "96": "صالون تجميل سبا مغسلة حلاق"
  };
  window.DP_ACTIVITIES = (window.DP_ACTIVITIES || []).map(g => ({ group: G[g.group] || g.group, popular: g.popular, items: g.items.map(([c, n]) => [c, N[n] || n]) }));
  const en = window.DP_ACT_WORDS || {};
  Object.keys(W).forEach(k => { en[k] = (en[k] ? en[k] + " " : "") + W[k]; });
  window.DP_ACT_WORDS = en;
})();
