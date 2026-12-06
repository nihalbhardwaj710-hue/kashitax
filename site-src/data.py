# Kashi Universe website content. Every text is (English, Hindi).
PHONE = '918317004490'
PHONE_SHOW = '+91 83170 04490'
EMAIL = 'kashitaxservices@gmail.com'

CATS = [
  ('gst',   ('GST', 'GST'), 'receipt'),
  ('itax',  ('Income Tax', 'आयकर'), 'calc'),
  ('loan',  ('Loan & Business', 'लोन और बिज़नेस'), 'brief'),
  ('docs',  ('Government Documents', 'सरकारी दस्तावेज़'), 'id'),
  ('forms', ('Students & Forms', 'छात्र और फ़ॉर्म'), 'cap'),
  ('other', ('Other Services', 'अन्य सेवाएँ'), 'chat'),
]

PAY_AFTER = ('Pay after the work is done', 'काम होने के बाद भुगतान')

S = []
def add(**k): S.append(k)

# ---------------- GST ----------------
add(slug='gst-registration', cat='gst', icon='receipt',
  name=('GST Registration', 'GST रजिस्ट्रेशन'),
  short=('Get your 15-digit GSTIN for your shop or business.', 'अपनी दुकान या बिज़नेस के लिए 15 अंकों का GSTIN पाएँ।'),
  lead=('We prepare and file your GST registration on the GST portal and follow up until you get your GST certificate. You only send documents on WhatsApp.',
        'हम GST पोर्टल पर आपका GST रजिस्ट्रेशन तैयार करके फ़ाइल करते हैं और GST सर्टिफ़िकेट मिलने तक फ़ॉलो-अप करते हैं। आपको बस WhatsApp पर दस्तावेज़ भेजने हैं।'),
  price='₹999', time=('1–3 working days to file', 'फ़ाइल करने में 1–3 कार्य दिवस'),
  rates=[(('New GST registration', 'नया GST रजिस्ट्रेशन'), '₹999')],
  steps=[
    (('Send your documents', 'दस्तावेज़ भेजें'), ('Send photos of the documents below on WhatsApp, or bring them to our office.', 'नीचे दिए दस्तावेज़ों की फ़ोटो WhatsApp पर भेजें, या ऑफ़िस ले आएँ।')),
    (('We check and fill the form', 'हम जाँचकर फ़ॉर्म भरते हैं'), ('Our tax team checks everything and prepares your application on the GST portal.', 'हमारी टैक्स टीम सब जाँचती है और GST पोर्टल पर आवेदन तैयार करती है।')),
    (('You verify with OTP', 'आप OTP से पुष्टि करें'), ('You share the OTP sent to your Aadhaar-linked mobile, and we submit the application.', 'आधार से जुड़े मोबाइल पर आया OTP बताएँ, और हम आवेदन जमा कर देते हैं।')),
    (('Get your GST certificate', 'GST सर्टिफ़िकेट पाएँ'), ('After the GST department approves it, we send your GSTIN and certificate PDF on WhatsApp.', 'GST विभाग की मंज़ूरी के बाद हम आपका GSTIN और सर्टिफ़िकेट PDF WhatsApp पर भेजते हैं।')),
  ],
  docs=[('PAN card of the owner', 'मालिक का पैन कार्ड'), ('Aadhaar card (linked to mobile)', 'आधार कार्ड (मोबाइल से जुड़ा)'), ('Passport-size photo', 'पासपोर्ट साइज़ फ़ोटो'),
        ('Shop address proof: electricity bill or property paper', 'दुकान के पते का प्रमाण: बिजली बिल या प्रॉपर्टी का कागज़'), ('If rented: rent agreement and owner NOC', 'किराये पर हो तो: किरायानामा और मालिक की NOC'),
        ('Bank proof: cancelled cheque or passbook first page', 'बैंक प्रमाण: कैंसिल चेक या पासबुक का पहला पेज'), ('Mobile number and email ID', 'मोबाइल नंबर और ईमेल आईडी')],
  faq=[
    (('Who needs GST registration?', 'GST रजिस्ट्रेशन किसे चाहिए?'), ('Businesses selling goods above ₹40 lakh a year (₹20 lakh for services), and anyone selling online or between states. Many people also take it to get bank loans or supply to bigger firms.', 'जिनकी सालाना बिक्री सामान में ₹40 लाख (सेवा में ₹20 लाख) से ज़्यादा हो, और जो ऑनलाइन या दूसरे राज्य में बेचते हैं। कई लोग बैंक लोन या बड़ी कंपनियों को माल देने के लिए भी लेते हैं।')),
    (('How long does it take?', 'कितना समय लगता है?'), ('We file within 1–3 working days. The GST department usually approves in about 7 working days; sometimes they ask a question, which we answer for you.', 'हम 1–3 कार्य दिवस में फ़ाइल कर देते हैं। GST विभाग आमतौर पर लगभग 7 कार्य दिवस में मंज़ूरी देता है; कभी सवाल पूछे तो जवाब हम देते हैं।')),
    (('Is there a government fee?', 'क्या सरकारी फ़ीस लगती है?'), ('No. GST registration has no government fee. You pay only our service charge.', 'नहीं। GST रजिस्ट्रेशन की कोई सरकारी फ़ीस नहीं है। सिर्फ़ हमारा सर्विस चार्ज लगता है।')),
  ])

add(slug='gst-return', cat='gst', icon='file',
  name=('GST Return Filing', 'GST रिटर्न फ़ाइलिंग'),
  short=('Monthly or quarterly GSTR-1 and GSTR-3B, on time.', 'मासिक या तिमाही GSTR-1 और GSTR-3B, समय पर।'),
  lead=('We file your GST returns on time from your sales and purchase bills, so you avoid late fees and notices.', 'हम आपके बिक्री और ख़रीद बिलों से GST रिटर्न समय पर फ़ाइल करते हैं, ताकि लेट फ़ीस और नोटिस से बचें।'),
  price='₹199', price_from=True, time=('1–3 working days', '1–3 कार्य दिवस'),
  rates=[(('Nil return (no sales)', 'निल रिटर्न (कोई बिक्री नहीं)'), '₹199'), (('Return, turnover up to ₹5 crore', 'रिटर्न, ₹5 करोड़ टर्नओवर तक'), '₹499')],
  steps=[
    (('Send your bills', 'बिल भेजें'), ('Send the month’s sales and purchase bills, or a list, on WhatsApp.', 'महीने के बिक्री और ख़रीद बिल, या उनकी लिस्ट, WhatsApp पर भेजें।')),
    (('We prepare the return', 'हम रिटर्न तैयार करते हैं'), ('We match your bills with GSTR-2B and work out the tax.', 'हम आपके बिलों को GSTR-2B से मिलाकर टैक्स निकालते हैं।')),
    (('You approve', 'आप मंज़ूरी दें'), ('We tell you the tax to pay. You pay the challan and share the OTP.', 'हम बताते हैं कितना टैक्स भरना है। आप चालान भरें और OTP बताएँ।')),
    (('Return filed', 'रिटर्न फ़ाइल'), ('We file and send you the filed return PDF.', 'हम फ़ाइल करके रिटर्न की PDF भेज देते हैं।')),
  ],
  docs=[('GST portal user ID (password stays with you)', 'GST पोर्टल यूज़र आईडी (पासवर्ड आपके पास)'), ('Sales bills of the month', 'महीने के बिक्री बिल'), ('Purchase bills of the month', 'महीने के ख़रीद बिल'), ('Mobile linked to GST for OTP', 'GST से जुड़ा मोबाइल (OTP के लिए)')],
  faq=[
    (('What are the due dates?', 'आख़िरी तारीख़ क्या है?'), ('For monthly filers, GSTR-1 is due by the 11th and GSTR-3B by the 20th of the next month. Quarterly (QRMP) filers have different dates; we track them for you.', 'मासिक फ़ाइल करने वालों के लिए GSTR-1 अगले महीने की 11 और GSTR-3B 20 तारीख़ तक। तिमाही (QRMP) वालों की तारीख़ें अलग हैं; हम आपके लिए ध्यान रखते हैं।')),
    (('What if I had no sales?', 'बिक्री न हुई हो तो?'), ('You still have to file a nil return. Our nil return charge is ₹199.', 'तब भी निल रिटर्न भरना ज़रूरी है। हमारा निल रिटर्न चार्ज ₹199 है।')),
  ])

add(slug='gst-annual-return', cat='gst', icon='file',
  name=('GST Annual Return (GSTR-9)', 'GST वार्षिक रिटर्न (GSTR-9)'),
  short=('Yearly GST return, matched with your monthly returns.', 'सालाना GST रिटर्न, मासिक रिटर्न से मिलाकर।'),
  lead=('We prepare GSTR-9 from your filed returns and books, and fix differences before filing.', 'हम आपके भरे गए रिटर्न और खातों से GSTR-9 तैयार करते हैं और फ़ाइल से पहले अंतर ठीक करते हैं।'),
  price='₹1,499', time=('3–5 working days', '3–5 कार्य दिवस'),
  rates=[(('GSTR-9 annual return', 'GSTR-9 वार्षिक रिटर्न'), '₹1,499')],
  steps=[(('Share GST login and books', 'GST लॉगिन और खाते दें'), ('Send your GST user ID and yearly sales and purchase details.', 'GST यूज़र आईडी और साल भर की बिक्री-ख़रीद का ब्योरा भेजें।')),
         (('We reconcile', 'हम मिलान करते हैं'), ('We match GSTR-1, GSTR-3B and your books.', 'हम GSTR-1, GSTR-3B और आपके खातों का मिलान करते हैं।')),
         (('File with OTP', 'OTP से फ़ाइल'), ('You approve, share the OTP, and we file and send the PDF.', 'आप मंज़ूरी दें, OTP बताएँ, और हम फ़ाइल करके PDF भेजते हैं।'))],
  docs=[('GST portal user ID', 'GST पोर्टल यूज़र आईडी'), ('Yearly sales and purchase summary', 'साल भर की बिक्री-ख़रीद का सारांश'), ('Mobile linked to GST', 'GST से जुड़ा मोबाइल')],
  faq=[(('Who has to file GSTR-9?', 'GSTR-9 किसे भरना है?'), ('Regular GST taxpayers with yearly turnover above ₹2 crore must file it; below that it is optional. We will tell you if you need it.', 'जिन नियमित करदाताओं का सालाना टर्नओवर ₹2 करोड़ से ज़्यादा है, उनके लिए ज़रूरी है; इससे कम पर वैकल्पिक है। आपको ज़रूरत है या नहीं, हम बता देंगे।'))])

add(slug='gst-changes-and-notices', cat='gst', icon='shield',
  name=('GST Changes, Notices & Cancellation', 'GST बदलाव, नोटिस और रद्दीकरण'),
  short=('Change address or partners, reply to notices, or close GST.', 'पता या पार्टनर बदलें, नोटिस का जवाब दें, या GST बंद करें।'),
  lead=('Got a GST notice, moved your shop, or closing the business? We handle the GST portal work and the reply.', 'GST नोटिस आया, दुकान बदली, या बिज़नेस बंद कर रहे हैं? GST पोर्टल का काम और जवाब हम संभालते हैं।'),
  price='₹699', price_from=True, time=('1–3 working days', '1–3 कार्य दिवस'),
  rates=[(('Change of details (address, mobile, partners)', 'विवरण में बदलाव (पता, मोबाइल, पार्टनर)'), '₹699'), (('Notice reply', 'नोटिस का जवाब'), '₹999'), (('GST cancellation', 'GST रद्द करना'), '₹999')],
  steps=[(('Send the notice or details', 'नोटिस या विवरण भेजें'), ('Send a photo of the notice, or tell us what to change.', 'नोटिस की फ़ोटो भेजें, या बताएँ क्या बदलना है।')),
         (('We draft and file', 'हम तैयार करके फ़ाइल करते हैं'), ('We prepare the reply or change request with the right documents.', 'हम सही दस्तावेज़ों के साथ जवाब या बदलाव का आवेदन तैयार करते हैं।')),
         (('Done', 'काम पूरा'), ('We file it with your OTP and send you the proof.', 'आपके OTP से फ़ाइल करके प्रमाण भेज देते हैं।'))],
  docs=[('GST notice copy (for notice reply)', 'GST नोटिस की कॉपी (जवाब के लिए)'), ('New address proof (for address change)', 'नए पते का प्रमाण (पता बदलने के लिए)'), ('GST portal user ID', 'GST पोर्टल यूज़र आईडी')],
  faq=[(('Can I ignore a GST notice?', 'क्या GST नोटिस को नज़रअंदाज़ कर सकते हैं?'), ('No. Every notice has a reply date. If it is missed, the department can pass an order or cancel your GST. Send it to us as soon as you get it.', 'नहीं। हर नोटिस की जवाब देने की तारीख़ होती है। चूकने पर विभाग आदेश दे सकता है या GST रद्द कर सकता है। मिलते ही हमें भेजें।'))])

add(slug='e-way-bill', cat='gst', icon='truck',
  name=('E-Way Bill', 'ई-वे बिल'),
  short=('E-way bill for moving goods worth more than ₹50,000.', '₹50,000 से ज़्यादा के माल की ढुलाई के लिए ई-वे बिल।'),
  lead=('Send us the invoice and vehicle number, and we generate the e-way bill within minutes during office hours.', 'बिल और गाड़ी नंबर भेजें, ऑफ़िस समय में हम कुछ ही मिनटों में ई-वे बिल बना देते हैं।'),
  price='₹99', time=('Same day', 'उसी दिन'),
  rates=[(('One e-way bill', 'एक ई-वे बिल'), '₹99')],
  steps=[(('Send invoice and vehicle number', 'बिल और गाड़ी नंबर भेजें'), ('Photo of the invoice, and the vehicle or transporter details.', 'बिल की फ़ोटो और गाड़ी या ट्रांसपोर्टर का विवरण।')),
         (('We generate it', 'हम बना देते हैं'), ('You get the e-way bill PDF on WhatsApp.', 'ई-वे बिल की PDF WhatsApp पर मिलती है।'))],
  docs=[('Tax invoice', 'टैक्स इनवॉइस'), ('Vehicle number or transporter ID', 'गाड़ी नंबर या ट्रांसपोर्टर आईडी'), ('E-way bill portal login', 'ई-वे बिल पोर्टल लॉगिन')],
  faq=[])

# ---------------- Income tax ----------------
add(slug='itr-filing', cat='itax', icon='calc',
  name=('Income Tax Return (ITR)', 'आयकर रिटर्न (ITR)'),
  short=('ITR for salary, pension, business or capital gains.', 'वेतन, पेंशन, व्यापार या कैपिटल गेन के लिए ITR।'),
  lead=('Our tax expert picks the right ITR form, claims every deduction you are allowed, and files your return so your refund comes on time.', 'हमारे टैक्स विशेषज्ञ सही ITR फ़ॉर्म चुनते हैं, हर मिलने वाली छूट लेते हैं, और रिटर्न फ़ाइल करते हैं ताकि रिफ़ंड समय पर आए।'),
  price='₹800', price_from=True, time=('1–2 working days', '1–2 कार्य दिवस'),
  rates=[(('ITR-1 (salary, pension)', 'ITR-1 (वेतन, पेंशन)'), '₹800'), (('ITR-4 (small business, presumptive)', 'ITR-4 (छोटा व्यापार, अनुमानित आय)'), '₹1,100'),
         (('ITR-2 (capital gains, more than one house)', 'ITR-2 (कैपिटल गेन, एक से ज़्यादा मकान)'), '₹2,200'), (('ITR-3 (business with books)', 'ITR-3 (खाते वाला व्यापार)'), '₹2,500'), (('Revised ITR', 'संशोधित ITR'), '₹700')],
  steps=[(('Send your documents', 'दस्तावेज़ भेजें'), ('Send Form 16 or income details, bank statement and investment proofs.', 'फ़ॉर्म 16 या आय का ब्योरा, बैंक स्टेटमेंट और निवेश के प्रमाण भेजें।')),
         (('We work out your tax', 'हम टैक्स निकालते हैं'), ('We compare old and new tax regime and tell you the tax or refund.', 'हम पुरानी और नई टैक्स व्यवस्था की तुलना करके टैक्स या रिफ़ंड बताते हैं।')),
         (('You approve', 'आप मंज़ूरी दें'), ('You check the summary and say yes.', 'आप सारांश देखकर हाँ कहें।')),
         (('Filed and verified', 'फ़ाइल और वेरिफ़ाई'), ('We file and e-verify with Aadhaar OTP, then send you the ITR-V PDF.', 'हम फ़ाइल करके आधार OTP से ई-वेरिफ़ाई करते हैं, फिर ITR-V PDF भेजते हैं।'))],
  docs=[('PAN and Aadhaar', 'पैन और आधार'), ('Form 16 or salary slips', 'फ़ॉर्म 16 या सैलरी स्लिप'), ('Bank statement for the year', 'साल भर का बैंक स्टेटमेंट'), ('Interest certificates (FD, savings)', 'ब्याज प्रमाण पत्र (FD, बचत खाता)'),
        ('Investment proofs: LIC, PPF, health insurance', 'निवेश प्रमाण: LIC, PPF, हेल्थ इंश्योरेंस'), ('Income tax login, if you have one', 'आयकर लॉगिन, अगर है')],
  faq=[(('What is the last date?', 'आख़िरी तारीख़ क्या है?'), ('For most people it is 31 July after the financial year ends, unless the government extends it. After that you can still file a belated return with a late fee.', 'ज़्यादातर लोगों के लिए वित्त वर्ष ख़त्म होने के बाद 31 जुलाई, जब तक सरकार बढ़ाए नहीं। उसके बाद लेट फ़ीस के साथ बिलेटेड रिटर्न भर सकते हैं।')),
       (('My income is below the tax limit. Should I file?', 'आय टैक्स सीमा से कम है, क्या भरना चाहिए?'), ('Yes, it helps. An ITR is proof of income for loans, visas and tenders, and it is the only way to get back TDS that was cut.', 'हाँ, फ़ायदा है। ITR लोन, वीज़ा और टेंडर के लिए आय का प्रमाण है, और कटा हुआ TDS वापस पाने का यही तरीका है।'))])

add(slug='tds-return', cat='itax', icon='file',
  name=('TDS Return', 'TDS रिटर्न'),
  short=('Quarterly TDS returns (24Q, 26Q) and Form 16/16A.', 'तिमाही TDS रिटर्न (24Q, 26Q) और फ़ॉर्म 16/16A।'),
  lead=('If you deduct TDS on salary, rent or contracts, we file your quarterly TDS return and issue certificates.', 'अगर आप वेतन, किराये या ठेके पर TDS काटते हैं, तो हम तिमाही TDS रिटर्न भरकर प्रमाण पत्र जारी करते हैं।'),
  price='₹1,000', time=('2–3 working days', '2–3 कार्य दिवस'),
  rates=[(('TDS return, per quarter', 'TDS रिटर्न, प्रति तिमाही'), '₹1,000')],
  steps=[(('Send deduction details', 'कटौती का ब्योरा भेजें'), ('Names, PAN and amounts of everyone you deducted TDS from, with challans.', 'जिनका TDS काटा उनके नाम, पैन, रकम और चालान।')),
         (('We file the return', 'हम रिटर्न भरते हैं'), ('We prepare and file the return on TRACES.', 'हम TRACES पर रिटर्न तैयार करके भरते हैं।')),
         (('Certificates issued', 'प्रमाण पत्र जारी'), ('We send Form 16 or 16A for your employees or vendors.', 'हम आपके कर्मचारियों या वेंडरों के लिए फ़ॉर्म 16 या 16A भेजते हैं।'))],
  docs=[('TAN of the deductor', 'कटौतीकर्ता का TAN'), ('Deductee names, PAN and amounts', 'जिनका TDS कटा उनके नाम, पैन और रकम'), ('TDS challan details', 'TDS चालान का विवरण')], faq=[])

add(slug='bookkeeping', cat='itax', icon='book',
  name=('Bookkeeping & Accounts', 'बुककीपिंग और हिसाब-किताब'),
  short=('Monthly accounts, so GST, ITR and loans are easy.', 'मासिक हिसाब-किताब, ताकि GST, ITR और लोन आसान हों।'),
  lead=('We keep your sales, purchases, expenses and bank entries up to date every month, so your returns and balance sheet are always ready.', 'हम हर महीने आपकी बिक्री, ख़रीद, ख़र्च और बैंक की एंट्री अपडेट रखते हैं, ताकि रिटर्न और बैलेंस शीट हमेशा तैयार रहें।'),
  price='₹1,200', price_from=True, price_unit=('per month', 'प्रति माह'), time=('Every month', 'हर महीने'),
  rates=[(('Bookkeeping, small business', 'बुककीपिंग, छोटा व्यापार'), ('From ₹1,200 / month', '₹1,200 / माह से'))],
  steps=[(('Share bills every month', 'हर महीने बिल भेजें'), ('Send bills and bank statement on WhatsApp.', 'बिल और बैंक स्टेटमेंट WhatsApp पर भेजें।')),
         (('We post entries', 'हम एंट्री करते हैं'), ('We record everything in accounting software.', 'हम सब कुछ अकाउंटिंग सॉफ़्टवेयर में दर्ज करते हैं।')),
         (('Monthly report', 'मासिक रिपोर्ट'), ('You get a short profit and stock summary.', 'आपको मुनाफ़े और स्टॉक का छोटा सारांश मिलता है।'))],
  docs=[('Sales and purchase bills', 'बिक्री और ख़रीद बिल'), ('Bank statement', 'बैंक स्टेटमेंट'), ('Expense bills', 'ख़र्च के बिल')], faq=[])

# ---------------- Loan & business ----------------
add(slug='udyam-registration', cat='loan', icon='badge',
  name=('Udyam (MSME) Registration', 'उद्यम (MSME) रजिस्ट्रेशन'),
  short=('MSME certificate for loans, subsidies and tenders.', 'लोन, सब्सिडी और टेंडर के लिए MSME सर्टिफ़िकेट।'),
  lead=('Udyam registration is the government certificate for small businesses. It helps with Mudra and PMEGP loans, subsidies and government tenders.', 'उद्यम रजिस्ट्रेशन छोटे व्यवसायों का सरकारी सर्टिफ़िकेट है। यह मुद्रा और PMEGP लोन, सब्सिडी और सरकारी टेंडर में काम आता है।'),
  price='₹449', time=('Same day', 'उसी दिन'),
  rates=[(('Udyam registration', 'उद्यम रजिस्ट्रेशन'), '₹449'), (('Fast: within 2 hours', 'फ़ास्ट: 2 घंटे में'), '₹499')],
  steps=[(('Send Aadhaar and PAN', 'आधार और पैन भेजें'), ('Plus your business name, address and bank details.', 'साथ में बिज़नेस का नाम, पता और बैंक विवरण।')),
         (('Verify with OTP', 'OTP से पुष्टि'), ('Share the OTP sent to your Aadhaar-linked mobile.', 'आधार से जुड़े मोबाइल पर आया OTP बताएँ।')),
         (('Get the certificate', 'सर्टिफ़िकेट पाएँ'), ('We send the Udyam certificate PDF on WhatsApp.', 'उद्यम सर्टिफ़िकेट की PDF WhatsApp पर भेजते हैं।'))],
  docs=[('Aadhaar card (linked to mobile)', 'आधार कार्ड (मोबाइल से जुड़ा)'), ('PAN card', 'पैन कार्ड'), ('Bank account number and IFSC', 'बैंक खाता नंबर और IFSC'), ('Business name, address and type of work', 'बिज़नेस का नाम, पता और काम का प्रकार')],
  faq=[(('Is Udyam registration free on the government site?', 'क्या सरकारी साइट पर उद्यम रजिस्ट्रेशन मुफ़्त है?'), ('Yes, the government charges no fee. Our ₹449 is only for doing the work correctly for you, with the right business codes.', 'हाँ, सरकार कोई फ़ीस नहीं लेती। हमारा ₹449 सिर्फ़ सही बिज़नेस कोड के साथ काम सही करने का चार्ज है।'))])

add(slug='project-report', cat='loan', icon='chart',
  name=('Project Report for Loan', 'लोन के लिए प्रोजेक्ट रिपोर्ट'),
  short=('Bank-ready project report for Mudra, PMEGP and CC loans.', 'मुद्रा, PMEGP और CC लोन के लिए बैंक लायक प्रोजेक्ट रिपोर्ट।'),
  lead=('Banks ask for a project report that shows your cost, income and repayment plan. We prepare it in the format banks accept, with a CA-certified option.', 'बैंक ऐसी प्रोजेक्ट रिपोर्ट माँगते हैं जिसमें लागत, आय और किस्त चुकाने की योजना हो। हम बैंक के मान्य फ़ॉर्मेट में बनाते हैं, CA प्रमाणित विकल्प के साथ।'),
  price='₹1,000', price_from=True, time=('2–4 working days', '2–4 कार्य दिवस'),
  rates=[(('Project report', 'प्रोजेक्ट रिपोर्ट'), ('From ₹1,000', '₹1,000 से')), (('CA-certified project report', 'CA प्रमाणित प्रोजेक्ट रिपोर्ट'), ('From ₹3,000', '₹3,000 से')), (('Balance sheet and P&L', 'बैलेंस शीट और P&L'), ('From ₹1,500', '₹1,500 से'))],
  steps=[(('Tell us your plan', 'अपनी योजना बताएँ'), ('Type of business, loan amount, machines and expected sales.', 'बिज़नेस का प्रकार, लोन की रकम, मशीनें और अनुमानित बिक्री।')),
         (('We prepare the report', 'हम रिपोर्ट बनाते हैं'), ('Cost of project, profit estimate, EMI and repayment for 5 years.', 'प्रोजेक्ट लागत, मुनाफ़े का अनुमान, EMI और 5 साल की किस्त योजना।')),
         (('Ready for the bank', 'बैंक के लिए तैयार'), ('You get a printed and PDF copy to submit.', 'जमा करने के लिए प्रिंट और PDF कॉपी मिलती है।'))],
  docs=[('Aadhaar and PAN', 'आधार और पैन'), ('Quotations of machines or stock', 'मशीनों या माल का कोटेशन'), ('Udyam certificate, if any', 'उद्यम सर्टिफ़िकेट, अगर है'), ('Last 2 years ITR (for existing business)', 'पिछले 2 साल का ITR (चल रहे बिज़नेस के लिए)')],
  faq=[(('Do you give the loan?', 'क्या लोन आप देते हैं?'), ('No. Loans are approved by the bank. We prepare the papers and help you apply properly so your file is complete.', 'नहीं। लोन बैंक मंज़ूर करता है। हम कागज़ तैयार करते हैं और सही तरीके से आवेदन में मदद करते हैं ताकि फ़ाइल पूरी रहे।'))])

add(slug='loan-assistance', cat='loan', icon='bank',
  name=('Mudra & PMEGP Loan Help', 'मुद्रा और PMEGP लोन सहायता'),
  short=('Online application and full paper file for business loans.', 'बिज़नेस लोन के लिए ऑनलाइन आवेदन और पूरी फ़ाइल।'),
  lead=('We fill your PMEGP or Mudra application online, prepare the documents the bank asks for, and guide you until the bank interview.', 'हम PMEGP या मुद्रा आवेदन ऑनलाइन भरते हैं, बैंक के माँगे दस्तावेज़ तैयार करते हैं, और बैंक इंटरव्यू तक मार्गदर्शन करते हैं।'),
  price=None, time=('Depends on the bank', 'बैंक पर निर्भर'),
  rates=[(('Loan application and file', 'लोन आवेदन और फ़ाइल'), ('Ask us', 'बात करें'))],
  steps=[(('Talk to us', 'हमसे बात करें'), ('Tell us your business idea and loan amount.', 'अपना बिज़नेस आइडिया और लोन की रकम बताएँ।')),
         (('We prepare the file', 'हम फ़ाइल तैयार करते हैं'), ('Udyam, project report and online application.', 'उद्यम, प्रोजेक्ट रिपोर्ट और ऑनलाइन आवेदन।')),
         (('Bank process', 'बैंक प्रक्रिया'), ('The bank checks and decides. We help with any papers they ask for.', 'बैंक जाँच करके फ़ैसला करता है। जो कागज़ माँगे, उसमें हम मदद करते हैं।'))],
  docs=[('Aadhaar, PAN and photo', 'आधार, पैन और फ़ोटो'), ('Education certificate', 'शैक्षिक प्रमाण पत्र'), ('Caste certificate (if claiming category benefit)', 'जाति प्रमाण पत्र (श्रेणी लाभ के लिए)'), ('Quotations and business address proof', 'कोटेशन और बिज़नेस के पते का प्रमाण')],
  faq=[])

# ---------------- Documents ----------------
def doc(slug, icon, name, short, lead, docs, extra=None, fee=None, time=('1–2 working days','1–2 कार्य दिवस')):
  rates=[(('Our service charge', 'हमारा सर्विस चार्ज'), '₹99')]
  if fee: rates.append((('Government fee', 'सरकारी फ़ीस'), fee))
  add(slug=slug, cat='docs', icon=icon, name=name, short=short, lead=lead, price='₹99', govt=True, time=time, rates=rates,
      steps=[(('Send documents', 'दस्तावेज़ भेजें'), ('Send clear photos of the documents on WhatsApp.', 'दस्तावेज़ों की साफ़ फ़ोटो WhatsApp पर भेजें।')),
             (('We fill and pay', 'हम भरकर फ़ीस जमा करते हैं'), ('We fill the official form and pay the government fee with you.', 'हम आधिकारिक फ़ॉर्म भरते हैं और आपके साथ सरकारी फ़ीस जमा करते हैं।')),
             (('Receipt and tracking', 'रसीद और ट्रैकिंग'), ('You get the receipt PDF, and we tell you the next step.', 'रसीद की PDF मिलती है, और हम अगला कदम बताते हैं।'))] + ([extra] if extra else []),
      docs=docs, faq=[])

doc('pan-card','id',('PAN Card (New or Correction)','पैन कार्ड (नया या सुधार)'),('New PAN, correction, or reprint.','नया पैन, सुधार, या दोबारा प्रिंट।'),
    ('Apply for a new PAN card or correct your name, date of birth or photo. We use the official NSDL (Protean) or UTI website.','नया पैन कार्ड बनवाएँ या नाम, जन्मतिथि या फ़ोटो ठीक करवाएँ। हम आधिकारिक NSDL (Protean) या UTI वेबसाइट इस्तेमाल करते हैं।'),
    [('Aadhaar card (linked to mobile)','आधार कार्ड (मोबाइल से जुड़ा)'),('Photo and signature','फ़ोटो और हस्ताक्षर'),('For correction: proof of the correct detail','सुधार के लिए: सही जानकारी का प्रमाण')], fee=('As per NSDL/UTI','NSDL/UTI के अनुसार'))
doc('passport','globe',('Passport (New or Renewal)','पासपोर्ट (नया या नवीनीकरण)'),('Online form and appointment at the Passport Seva Kendra.','ऑनलाइन फ़ॉर्म और पासपोर्ट सेवा केंद्र में अपॉइंटमेंट।'),
    ('We fill your Passport Seva form, pay the fee and book the earliest appointment, and tell you which originals to carry.','हम पासपोर्ट सेवा फ़ॉर्म भरते हैं, फ़ीस जमा करते हैं, सबसे जल्दी अपॉइंटमेंट बुक करते हैं, और बताते हैं कौन-से असली दस्तावेज़ ले जाने हैं।'),
    [('Aadhaar card','आधार कार्ड'),('10th marksheet or birth certificate','10वीं की मार्कशीट या जन्म प्रमाण पत्र'),('Old passport (for renewal)','पुराना पासपोर्ट (नवीनीकरण के लिए)')],
    extra=(('Visit the Passport Seva Kendra','पासपोर्ट सेवा केंद्र जाएँ'),('Go on your appointment date with original documents. Police verification follows.','अपॉइंटमेंट की तारीख़ पर असली दस्तावेज़ लेकर जाएँ। इसके बाद पुलिस वेरिफ़िकेशन होता है।')),
    fee=('As per Passport Seva','पासपोर्ट सेवा के अनुसार'))
doc('driving-licence','car',('Driving Licence','ड्राइविंग लाइसेंस'),('Learner licence, permanent licence, renewal.','लर्नर लाइसेंस, स्थायी लाइसेंस, नवीनीकरण।'),
    ('We apply on the Parivahan website for your learner or permanent licence, or renewal, and book your test slot.','हम परिवहन वेबसाइट पर लर्नर या स्थायी लाइसेंस, या नवीनीकरण के लिए आवेदन करते हैं, और टेस्ट स्लॉट बुक करते हैं।'),
    [('Aadhaar card','आधार कार्ड'),('Passport-size photo and signature','पासपोर्ट साइज़ फ़ोटो और हस्ताक्षर'),('Learner licence number (for permanent licence)','लर्नर लाइसेंस नंबर (स्थायी के लिए)')], fee=('As per Parivahan','परिवहन के अनुसार'))
doc('voter-id','id',('Voter ID Card','वोटर आईडी कार्ड'),('New voter card, correction or address change.','नया वोटर कार्ड, सुधार या पता बदलना।'),
    ('Apply for a new voter ID or correct your details on the Election Commission portal.','चुनाव आयोग पोर्टल पर नया वोटर आईडी बनवाएँ या विवरण ठीक करवाएँ।'),
    [('Aadhaar card','आधार कार्ड'),('Passport-size photo','पासपोर्ट साइज़ फ़ोटो'),('Age proof (for new card)','उम्र का प्रमाण (नए कार्ड के लिए)')])
doc('ration-card','id',('Ration Card','राशन कार्ड'),('New ration card, add or remove a member.','नया राशन कार्ड, सदस्य जोड़ना या हटाना।'),
    ('We apply on the UP Food and Civil Supplies portal for a new card or member changes.','हम UP खाद्य एवं रसद पोर्टल पर नए कार्ड या सदस्य बदलाव के लिए आवेदन करते हैं।'),
    [('Aadhaar of all members','सभी सदस्यों का आधार'),('Head of family photo','परिवार के मुखिया की फ़ोटो'),('Income certificate','आय प्रमाण पत्र'),('Bank passbook','बैंक पासबुक')])
doc('ayushman-and-e-shram','heart',('Ayushman Card & e-Shram Card','आयुष्मान कार्ड और ई-श्रम कार्ड'),('Health card and labour card for eligible families.','पात्र परिवारों के लिए स्वास्थ्य कार्ड और श्रमिक कार्ड।'),
    ('We check if you are eligible and make your Ayushman Bharat card or e-Shram card.','हम पात्रता जाँचकर आपका आयुष्मान भारत कार्ड या ई-श्रम कार्ड बनाते हैं।'),
    [('Aadhaar card (linked to mobile)','आधार कार्ड (मोबाइल से जुड़ा)'),('Ration card (for Ayushman)','राशन कार्ड (आयुष्मान के लिए)'),('Bank account details (for e-Shram)','बैंक खाता विवरण (ई-श्रम के लिए)')], time=('Same day','उसी दिन'))
doc('traffic-challan','car',('Traffic Challan Payment','ट्रैफ़िक चालान भुगतान'),('Check and pay e-challans online.','ई-चालान देखें और ऑनलाइन भरें।'),
    ('We check pending challans on your vehicle and pay them online, and give you the receipt.','हम आपकी गाड़ी के बकाया चालान देखकर ऑनलाइन भरते हैं, और रसीद देते हैं।'),
    [('Vehicle number','गाड़ी नंबर'),('Challan number, if you have it','चालान नंबर, अगर है')], fee=('Challan amount','चालान की रकम'), time=('Same day','उसी दिन'))

# ---------------- Students & forms ----------------
add(slug='govt-job-form', cat='forms', icon='cap',
  name=('Government Job Form', 'सरकारी नौकरी फ़ॉर्म'),
  short=('UP and all-India job forms, filled without mistakes.', 'UP और पूरे भारत की नौकरी के फ़ॉर्म, बिना गलती।'),
  lead=('UP Police, UPSSSC, SSC, Railway, Bank and more. We fill your form, upload photo and signature in the right size, and send you the confirmation page.', 'UP पुलिस, UPSSSC, SSC, रेलवे, बैंक और बहुत कुछ। हम आपका फ़ॉर्म भरते हैं, फ़ोटो-हस्ताक्षर सही साइज़ में अपलोड करते हैं, और कन्फ़र्मेशन पेज भेजते हैं।'),
  price='₹199', price_from=True, govt=True, time=('Same day', 'उसी दिन'), jobs=True,
  rates=[(('Government job form', 'सरकारी नौकरी फ़ॉर्म'), ('From ₹199', '₹199 से')), (('Exam fee', 'परीक्षा शुल्क'), ('As per notice', 'नोटिस के अनुसार'))],
  steps=[(('Pick your form', 'फ़ॉर्म चुनें'), ('See all open forms with last dates on our Govt Jobs page.', 'हमारे सरकारी नौकरी पेज पर सभी खुले फ़ॉर्म आख़िरी तारीख़ के साथ देखें।')),
         (('Send documents', 'दस्तावेज़ भेजें'), ('Marksheets, Aadhaar, photo, signature and certificates.', 'मार्कशीट, आधार, फ़ोटो, हस्ताक्षर और प्रमाण पत्र।')),
         (('We fill and you check', 'हम भरते हैं, आप जाँचें'), ('We send a preview to check before final submit.', 'फ़ाइनल सबमिट से पहले जाँचने के लिए प्रीव्यू भेजते हैं।')),
         (('Confirmation page', 'कन्फ़र्मेशन पेज'), ('After the fee is paid, you get the final PDF.', 'फ़ीस जमा होने के बाद फ़ाइनल PDF मिलती है।'))],
  docs=[('10th and 12th marksheets', '10वीं और 12वीं की मार्कशीट'), ('Aadhaar card', 'आधार कार्ड'), ('Recent photo and signature', 'हाल की फ़ोटो और हस्ताक्षर'), ('Caste, domicile, income certificate (if needed)', 'जाति, निवास, आय प्रमाण पत्र (ज़रूरत हो तो)'), ('Graduation marksheet (if needed)', 'स्नातक की मार्कशीट (ज़रूरत हो तो)')],
  faq=[(('Do I pay before the form is filled?', 'क्या फ़ॉर्म भरने से पहले पैसे देने हैं?'), ('No. Our service charge is paid after the form is filled. Only the exam fee is paid at the time of filling, directly to the exam body.', 'नहीं। हमारा सर्विस चार्ज फ़ॉर्म भरने के बाद लगता है। सिर्फ़ परीक्षा शुल्क भरते समय सीधे परीक्षा संस्था को जाता है।'))])

add(slug='admission-exam-form', cat='forms', icon='book',
  name=('Admission & Exam Forms', 'एडमिशन और परीक्षा फ़ॉर्म'),
  short=('College admission, entrance exam and university forms.', 'कॉलेज एडमिशन, प्रवेश परीक्षा और यूनिवर्सिटी फ़ॉर्म।'),
  lead=('CUET, B.Ed, D.El.Ed, ITI, polytechnic, university admission and exam forms, filled carefully with the right category and documents.', 'CUET, B.Ed, D.El.Ed, ITI, पॉलिटेक्निक, यूनिवर्सिटी एडमिशन और परीक्षा फ़ॉर्म, सही श्रेणी और दस्तावेज़ों के साथ ध्यान से भरे जाते हैं।'),
  price='₹199', price_from=True, govt=True, time=('Same day', 'उसी दिन'),
  rates=[(('Admission or exam form', 'एडमिशन या परीक्षा फ़ॉर्म'), ('From ₹199', '₹199 से')), (('Internship or private job form', 'इंटर्नशिप या प्राइवेट नौकरी फ़ॉर्म'), ('From ₹199', '₹199 से'))],
  steps=[(('Send the form name and documents', 'फ़ॉर्म का नाम और दस्तावेज़ भेजें'), ('Tell us which form, and send marksheets, photo and signature.', 'कौन-सा फ़ॉर्म है बताएँ, और मार्कशीट, फ़ोटो, हस्ताक्षर भेजें।')),
         (('We fill it', 'हम भरते हैं'), ('You check the preview before final submit.', 'फ़ाइनल सबमिट से पहले आप प्रीव्यू जाँचें।')),
         (('Final PDF', 'फ़ाइनल PDF'), ('You get the confirmation page on WhatsApp.', 'कन्फ़र्मेशन पेज WhatsApp पर मिलता है।'))],
  docs=[('Marksheets', 'मार्कशीट'), ('Aadhaar card', 'आधार कार्ड'), ('Photo and signature', 'फ़ोटो और हस्ताक्षर'), ('Category certificates (if needed)', 'श्रेणी प्रमाण पत्र (ज़रूरत हो तो)')], faq=[])

add(slug='scholarship', cat='forms', icon='star',
  name=('Scholarship Forms', 'छात्रवृत्ति फ़ॉर्म'),
  short=('UP Scholarship, NSP and private scholarships.', 'UP छात्रवृत्ति, NSP और प्राइवेट छात्रवृत्तियाँ।'),
  lead=('We fill new and renewal scholarship forms, fix mistakes in UP Scholarship, and check your form before final lock so it is not rejected.', 'हम नए और नवीनीकरण छात्रवृत्ति फ़ॉर्म भरते हैं, UP छात्रवृत्ति की गलतियाँ सुधारते हैं, और फ़ाइनल लॉक से पहले जाँचते हैं ताकि फ़ॉर्म रिजेक्ट न हो।'),
  price='₹51', price_from=True, time=('Same day', 'उसी दिन'), sch=True,
  rates=[(('UP Scholarship document check', 'UP छात्रवृत्ति दस्तावेज़ जाँच'), '₹51'), (('UP Scholarship correction', 'UP छात्रवृत्ति सुधार'), '₹150'), (('New scholarship form', 'नया छात्रवृत्ति फ़ॉर्म'), ('From ₹199', '₹199 से'))],
  steps=[(('Send your details', 'विवरण भेजें'), ('Aadhaar, marksheets, income and caste certificate, bank passbook.', 'आधार, मार्कशीट, आय और जाति प्रमाण पत्र, बैंक पासबुक।')),
         (('We fill or correct', 'हम भरते या सुधारते हैं'), ('We match every detail with your certificates.', 'हम हर जानकारी को आपके प्रमाण पत्रों से मिलाते हैं।')),
         (('Final print', 'फ़ाइनल प्रिंट'), ('You get the final print to submit at your college.', 'कॉलेज में जमा करने के लिए फ़ाइनल प्रिंट मिलता है।'))],
  docs=[('Aadhaar card', 'आधार कार्ड'), ('Previous year marksheet', 'पिछले साल की मार्कशीट'), ('Income and caste certificate', 'आय और जाति प्रमाण पत्र'), ('Fee receipt', 'फ़ीस की रसीद'), ('Bank passbook (Aadhaar seeded)', 'बैंक पासबुक (आधार से जुड़ा)')], faq=[])

# ---------------- Other ----------------
add(slug='resume-and-biodata', cat='other', icon='file',
  name=('Resume, CV & Biodata', 'रिज़्यूमे, CV और बायोडाटा'),
  short=('Clean, professional resume or marriage biodata.', 'साफ़, प्रोफ़ेशनल रिज़्यूमे या शादी का बायोडाटा।'),
  lead=('We write and design your resume for jobs, or a neat biodata, and give you the PDF and print.', 'हम नौकरी के लिए रिज़्यूमे या सुंदर बायोडाटा लिखकर डिज़ाइन करते हैं, और PDF व प्रिंट देते हैं।'),
  price='₹99', time=('Same day', 'उसी दिन'),
  rates=[(('Resume, CV or biodata', 'रिज़्यूमे, CV या बायोडाटा'), '₹99')],
  steps=[(('Share your details', 'अपना विवरण दें'), ('Education, work, skills and a photo.', 'पढ़ाई, काम, कौशल और फ़ोटो।')),
         (('We design it', 'हम डिज़ाइन करते हैं'), ('You get a preview to check.', 'जाँचने के लिए प्रीव्यू मिलता है।')),
         (('PDF and print', 'PDF और प्रिंट'), ('Final PDF on WhatsApp, print at the office.', 'फ़ाइनल PDF WhatsApp पर, प्रिंट ऑफ़िस में।'))],
  docs=[('Education details', 'पढ़ाई का विवरण'), ('Work experience', 'काम का अनुभव'), ('Photo', 'फ़ोटो')], faq=[])

add(slug='complaints-and-certificates', cat='other', icon='chat',
  name=('Complaints, e-FIR & Certificates', 'शिकायत, e-FIR और प्रमाण पत्र'),
  short=('CM Helpline, IGRS, electricity, bank, lost phone, character certificate.', 'CM हेल्पलाइन, IGRS, बिजली, बैंक, खोया फ़ोन, चरित्र प्रमाण पत्र।'),
  lead=('We register your complaint on the right government portal, file a lost phone or document report, or apply for a character certificate, and track it with you.', 'हम सही सरकारी पोर्टल पर आपकी शिकायत दर्ज करते हैं, खोए फ़ोन या दस्तावेज़ की रिपोर्ट करते हैं, या चरित्र प्रमाण पत्र का आवेदन करते हैं, और साथ में ट्रैक करते हैं।'),
  price='₹99', price_from=True, time=('Same day', 'उसी दिन'),
  rates=[(('CM Helpline, IGRS complaint', 'CM हेल्पलाइन, IGRS शिकायत'), ('From ₹99', '₹99 से')), (('Electricity or bank complaint', 'बिजली या बैंक शिकायत'), ('From ₹99', '₹99 से')),
         (('Lost phone or document report (e-FIR)', 'खोए फ़ोन या दस्तावेज़ की रिपोर्ट (e-FIR)'), ('From ₹99', '₹99 से')), (('Character certificate', 'चरित्र प्रमाण पत्र'), ('From ₹99', '₹99 से'))],
  steps=[(('Tell us the problem', 'समस्या बताएँ'), ('Send details and any papers you have.', 'विवरण और जो भी कागज़ हैं भेजें।')),
         (('We file it', 'हम दर्ज करते हैं'), ('On the right portal, with a reference number.', 'सही पोर्टल पर, रेफ़रेंस नंबर के साथ।')),
         (('Follow-up', 'फ़ॉलो-अप'), ('We check the status and tell you the next step.', 'हम स्टेटस देखकर अगला कदम बताते हैं।'))],
  docs=[('Aadhaar card', 'आधार कार्ड'), ('Bill, account or phone details', 'बिल, खाता या फ़ोन का विवरण'), ('Any earlier complaint number', 'पहले की शिकायत संख्या, अगर है')], faq=[])

BY = {s['slug']: s for s in S}

TEAM = [
  dict(id='nihal', img='nihal.jpg', name=('Nihal Bhardwaj','Nihal Bhardwaj'), role=('Founder and Director','संस्थापक और निदेशक'),
       work=('Talks to every customer, manages all applications and runs the office, the Kashi Universe app and this website.','हर ग्राहक से बात करते हैं, सभी आवेदन संभालते हैं, और ऑफ़िस, Kashi Universe ऐप और यह वेबसाइट चलाते हैं।'),
       edu=('12th, ITI Fitter (NCVT), DCA','12वीं, ITI फ़िटर (NCVT), DCA'),
       exp=('Samsung Electronics (apprenticeship), Dixon Technologies (2 years), runs Kashi Self Study Hall & Library','सैमसंग इलेक्ट्रॉनिक्स (अप्रेंटिसशिप), डिक्सन टेक्नोलॉजीज़ (2 साल), काशी सेल्फ़ स्टडी हॉल एवं लाइब्रेरी के संचालक'),
       contact=True),
  dict(id='rudra', img='rudra.jpg', name=('Rudra Pratap Bhardwaj','Rudra Pratap Bhardwaj'), role=('Head of Taxation, CA Final','टैक्सेशन प्रमुख, CA फ़ाइनल'),
       work=('Handles GST, income tax, TDS and accounts work.','GST, आयकर, TDS और हिसाब-किताब का काम देखते हैं।'),
       edu=('B.Com (Delhi University), CA Foundation and Intermediate cleared, now in CA Final articleship','B.Com (दिल्ली विश्वविद्यालय), CA फ़ाउंडेशन और इंटरमीडिएट पास, अभी CA फ़ाइनल आर्टिकलशिप'),
       exp=None),
  dict(id='kritman', img='kritman.jpg', name=('Kritman Kumar','Kritman Kumar'), role=('Online Applications Lead','ऑनलाइन आवेदन प्रमुख'),
       work=('Fills job, exam, admission and scholarship forms.','नौकरी, परीक्षा, एडमिशन और छात्रवृत्ति फ़ॉर्म भरते हैं।'),
       edu=('St. Xavier’s, Ballia; O Level (computer)','सेंट ज़ेवियर्स, बलिया; O लेवल (कंप्यूटर)'),
       exp=('About 1 year of filling all types of online forms','लगभग 1 साल से हर तरह के ऑनलाइन फ़ॉर्म भरने का अनुभव')),
  dict(id='kishan', img='kishan.jpg', name=('Kishan Vishwakarma','Kishan Vishwakarma'), role=('Office and Accounts Associate','ऑफ़िस और अकाउंट्स सहायक'),
       work=('Keeps files in order, scans documents and collects bills and data from customers.','फ़ाइलें व्यवस्थित रखते हैं, दस्तावेज़ स्कैन करते हैं, और ग्राहकों से बिल व डेटा लाते हैं।'),
       edu=None, exp=('Training in account management','अकाउंट मैनेजमेंट की ट्रेनिंग')),
]

HOME_FAQ = [
  (('Do I have to come to the office?', 'क्या ऑफ़िस आना ज़रूरी है?'), ('No. Most work is done on WhatsApp: send documents, we do the work, and you get the PDF. You are always welcome at the office too.', 'नहीं। ज़्यादातर काम WhatsApp पर होता है: दस्तावेज़ भेजें, हम काम करें, और PDF आपको मिले। आप ऑफ़िस भी आ सकते हैं।')),
  (('When do I pay?', 'भुगतान कब करना है?'), ('For most work you pay after it is done, by UPI or cash. Government fees, where they apply, are paid at the time of filing.', 'ज़्यादातर काम में भुगतान काम होने के बाद, UPI या नकद से। सरकारी फ़ीस (जहाँ लगती है) फ़ाइल करते समय जमा होती है।')),
  (('Is my data safe?', 'क्या मेरी जानकारी सुरक्षित है?'), ('We use your documents only for your work and never ask for your passwords. You share OTPs only when you approve a filing.', 'हम आपके दस्तावेज़ सिर्फ़ आपके काम के लिए इस्तेमाल करते हैं और कभी पासवर्ड नहीं माँगते। OTP आप तभी बताते हैं जब फ़ाइलिंग को मंज़ूरी देते हैं।')),
  (('Are you a government office?', 'क्या आप सरकारी दफ़्तर हैं?'), ('No. Kashi Universe is a private service centre. We fill forms on the official government websites for you.', 'नहीं। Kashi Universe एक निजी सेवा केंद्र है। हम आपके लिए आधिकारिक सरकारी वेबसाइटों पर फ़ॉर्म भरते हैं।')),
]
