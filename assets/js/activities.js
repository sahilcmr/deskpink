/* Business activities for the "Your activity" list.
   Every division of the Saudi national classification of economic activities (ISIC4),
   grouped by section. The full national list has more than 2,800 detailed activities;
   visitors can pick the closest division here, or choose "Other" and type their own.
   Sections O, T and U (government, households, international bodies) are left out
   because companies don't register under them, and division 92 (gambling) is left out. */
window.DP_ACTIVITIES = [
  { group: "Popular", popular: true, items: [
    ["70", "Management consultancy"],
    ["62", "Computer programming and IT consultancy"],
    ["73", "Advertising and market research"],
    ["46", "Wholesale trade"],
    ["47", "Retail trade and e-commerce"],
    ["71", "Architecture and engineering"],
    ["69", "Legal and accounting"]
  ]},
  { group: "Agriculture, forestry and fishing", items: [
    ["01", "Crop and animal production"], ["02", "Forestry and logging"], ["03", "Fishing and aquaculture"]
  ]},
  { group: "Mining and quarrying", items: [
    ["05", "Coal and lignite mining"], ["06", "Crude petroleum and natural gas extraction"], ["07", "Metal ore mining"],
    ["08", "Other mining and quarrying"], ["09", "Mining support services"]
  ]},
  { group: "Manufacturing", items: [
    ["10", "Food products"], ["11", "Beverages"], ["12", "Tobacco products"], ["13", "Textiles"], ["14", "Clothing"],
    ["15", "Leather products"], ["16", "Wood and cork products"], ["17", "Paper and paper products"],
    ["18", "Printing and reproduction of recorded media"], ["19", "Coke and refined petroleum products"],
    ["20", "Chemicals and chemical products"], ["21", "Pharmaceutical products"], ["22", "Rubber and plastic products"],
    ["23", "Glass, ceramics, cement and other mineral products"], ["24", "Basic metals"], ["25", "Fabricated metal products"],
    ["26", "Computers, electronics and optical products"], ["27", "Electrical equipment"], ["28", "Machinery and equipment"],
    ["29", "Motor vehicles and trailers"], ["30", "Other transport equipment"], ["31", "Furniture"], ["32", "Other manufacturing"],
    ["33", "Repair and installation of machinery"]
  ]},
  { group: "Energy, water and waste", items: [
    ["35", "Electricity, gas and air conditioning supply"], ["36", "Water collection, treatment and supply"], ["37", "Sewerage"],
    ["38", "Waste collection, treatment and recycling"], ["39", "Remediation and other waste management"]
  ]},
  { group: "Construction", items: [
    ["41", "Construction of buildings"], ["42", "Civil engineering"], ["43", "Specialised construction work"]
  ]},
  { group: "Trade", items: [
    ["45", "Sale and repair of motor vehicles"], ["46", "Wholesale trade"], ["47", "Retail trade and e-commerce"]
  ]},
  { group: "Transport and storage", items: [
    ["49", "Land transport"], ["50", "Water transport"], ["51", "Air transport"],
    ["52", "Warehousing and logistics support"], ["53", "Postal and courier services"]
  ]},
  { group: "Hospitality", items: [
    ["55", "Hotels and accommodation"], ["56", "Restaurants, cafes and catering"]
  ]},
  { group: "Information and communication", items: [
    ["58", "Publishing"], ["59", "Film, video, TV and music production"], ["60", "Broadcasting"], ["61", "Telecommunications"],
    ["62", "Computer programming and IT consultancy"], ["63", "Information services, data and web portals"]
  ]},
  { group: "Finance and insurance", items: [
    ["64", "Financial services"], ["65", "Insurance and reinsurance"], ["66", "Financial and insurance support services"]
  ]},
  { group: "Real estate", items: [
    ["68", "Real estate activities"]
  ]},
  { group: "Professional, scientific and technical", items: [
    ["69", "Legal and accounting"], ["70", "Management consultancy and head offices"], ["71", "Architecture and engineering"],
    ["72", "Scientific research and development"], ["73", "Advertising and market research"],
    ["74", "Design, photography, translation and other professional services"], ["75", "Veterinary activities"]
  ]},
  { group: "Administrative and support services", items: [
    ["77", "Rental and leasing"], ["78", "Recruitment and employment"], ["79", "Travel agencies and tour operators"],
    ["80", "Security services"], ["81", "Facility management, cleaning and landscaping"],
    ["82", "Office support and other business support services"]
  ]},
  { group: "Education", items: [
    ["85", "Education and training"]
  ]},
  { group: "Health and social care", items: [
    ["86", "Health services"], ["87", "Residential care"], ["88", "Social work"]
  ]},
  { group: "Arts, entertainment and sport", items: [
    ["90", "Creative arts and entertainment"], ["91", "Libraries, museums and cultural activities"],
    ["93", "Sports, amusement and recreation"]
  ]},
  { group: "Other services", items: [
    ["94", "Membership organisations"], ["95", "Repair of computers and household goods"], ["96", "Other personal services"]
  ]}
];

/* Everyday words people type, matched to each division code, so "software" finds 62 and "contracting" finds 41 and 43. */
window.DP_ACT_WORDS = {
  "01": "farm farming agriculture livestock dates", "03": "fish seafood", "06": "oil gas petroleum", "09": "oilfield services drilling",
  "10": "food factory bakery dairy", "13": "fabric textile", "14": "garments fashion abaya clothing", "18": "printing print shop",
  "20": "chemical", "21": "pharma medicine drugs", "22": "plastic packaging", "23": "cement glass tiles ceramics", "25": "steel fabrication metal works",
  "26": "electronics devices", "27": "electrical panels cables", "28": "machines industrial equipment", "31": "furniture carpentry", "33": "maintenance industrial repair",
  "35": "energy power solar electricity", "38": "recycling waste", "41": "contracting contractor general contracting building", "42": "infrastructure roads civil works",
  "43": "contracting fit-out fitout mep electrical plumbing hvac interior works", "45": "cars car showroom auto workshop garage",
  "46": "trading general trading import export distribution supply", "47": "ecommerce e-commerce online shop store retail marketplace",
  "49": "transport trucking freight", "52": "logistics freight forwarding shipping customs clearance warehouse", "53": "delivery courier last mile",
  "55": "hotel hospitality accommodation", "56": "restaurant cafe coffee food truck catering cloud kitchen", "58": "publishing books magazines software publishing",
  "59": "media production film video photography studio podcast", "61": "telecom internet isp", "62": "software it tech technology app apps saas web development cloud cybersecurity ai",
  "63": "data hosting web portal platform", "64": "fintech investment finance", "66": "brokerage insurance broker payments", "68": "real estate property brokerage leasing facility",
  "69": "law lawyer legal audit accounting bookkeeping tax zakat", "70": "consulting consultancy consultant business strategy management advisory holding",
  "71": "engineering consultancy architect design office surveying", "72": "research r&d lab", "73": "marketing digital agency advertising branding media buying pr",
  "74": "design graphic interior design translation photography", "77": "car rental equipment rental leasing", "78": "recruitment manpower staffing hr outsourcing",
  "79": "travel agency tourism tours umrah hajj", "80": "security guards", "81": "cleaning facility management maintenance landscaping pest control",
  "82": "business services call centre admin events organising", "85": "training courses academy school education", "86": "clinic medical healthcare dental",
  "90": "events entertainment arts", "93": "gym fitness sports events entertainment", "95": "phone repair computer repair", "96": "beauty salon spa laundry barber"
};
