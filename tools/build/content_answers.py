# -*- coding: utf-8 -*-
"""The answers hub: one page per question people ask search engines and AI assistants.
Each answer opens with a direct, dated, sourced reply that includes the price where it matters."""
from content_guides import L
from answers_1 import ANSWERS_1
from answers_2 import ANSWERS_2
from answers_3 import ANSWERS_3
from answers_4 import ANSWERS_4
from answers_5 import ANSWERS_5

ANSWERS = ANSWERS_1 + ANSWERS_2 + ANSWERS_3 + ANSWERS_4 + ANSWERS_5
BY_SLUG = {a["slug"]: a for a in ANSWERS}

CLUSTERS = [  # key, label, one-line intro
    ("ninety", L("The 90-day rule", "قاعدة الـ90 يوماً"), L("Licensing every CR activity within 90 days.", "ترخيص كل نشاط في السجل خلال 90 يوماً.")),
    ("ejar", L("Ejar contracts", "عقود إيجار"), L("What Ejar is, who needs it and how to get one.", "ما منصة إيجار ومن يحتاجها وكيف تحصل على عقد.")),
    ("cr", L("CR, national address and Balady", "السجل التجاري والعنوان الوطني وبلدي"), L("Keeping your company's registrations in good standing.", "الحفاظ على سلامة تسجيلات شركتك.")),
    ("cost", L("Prices and costs", "الأسعار والتكاليف"), L("What an Ejar address costs, in riyals, dollars and dirhams.", "تكلفة العنوان الموثق على إيجار بالريال والدولار والدرهم.")),
    ("vo", L("How a Balady-ready office works", "كيف يعمل المكتب الجاهز لبلدي"), L("What you get, what you don't, and how fast.", "ما تحصل عليه وما لا يشمله ومدة الإنجاز.")),
    ("abroad", L("Foreign owners and founders abroad", "الملاك الأجانب ورواد الأعمال في الخارج"), L("MISA, GCC owners, apostilles and working remotely.", "ميسا وملاك الخليج والأبوستيل والعمل عن بُعد.")),
]
CLUSTER = {k: (lab, intro) for k, lab, intro in CLUSTERS}

HUB = {
    "path": "answers/", "og": "answers",
    "title": L("Ejar, CR and Balady Questions Answered (2026) | Desk Pink", "إجابات أسئلة إيجار والسجل التجاري وبلدي (2026) | ديسك بينك"),
    "desc": L("Direct, dated answers to 48 questions about Saudi Arabia's 90-day CR licensing rule, Ejar contracts, Balady, the national address, prices and setting up from abroad.",
              "إجابات مباشرة ومؤرخة عن 48 سؤالاً حول قاعدة الـ90 يوماً لترخيص أنشطة السجل التجاري، وعقود إيجار، وبلدي، والعنوان الوطني، والأسعار، والتأسيس من الخارج."),
    "crumb": L("Answers", "إجابات"),
    "eyebrow": L("Answers", "إجابات"),
    "h1a": L("Straight answers", "إجابات مباشرة"),
    "h1b": L("on Ejar, CR and Balady.", "عن إيجار والسجل وبلدي."),
    "short": L("48 questions founders ask about the 90-day rule, Ejar contracts, Balady, the national address and running a Saudi company from abroad. Each answer is short, dated and backed by official sources.",
               "48 سؤالاً يطرحها رواد الأعمال حول قاعدة الـ90 يوماً وعقود إيجار وبلدي والعنوان الوطني وإدارة شركة سعودية من الخارج. كل إجابة مختصرة ومؤرخة ومدعومة بمصادر رسمية."),
}

# Which answers to show on each guide page, under "Quick answers"
GUIDE_ANSWERS = {
    "ejar-requirement": ["what-is-ejar", "is-ejar-mandatory-for-commercial-leases", "do-i-need-ejar-for-balady", "can-a-virtual-office-give-an-ejar-contract", "can-i-use-a-residential-lease", "is-ejar-the-same-as-ejari", "what-happens-if-my-ejar-contract-expires"],
    "90-day-activity-licence-rule": ["what-happens-after-90-days", "does-the-90-day-rule-cancel-my-cr", "can-the-90-day-deadline-be-extended", "which-licence-for-an-office-activity", "how-to-check-the-90-day-deadline", "how-fast-can-i-get-an-ejar-address", "what-if-a-cr-activity-needs-no-licence"],
    "national-address": ["how-to-get-a-national-address-for-a-company", "is-a-national-address-mandatory", "update-cr-after-an-address-change", "can-a-virtual-office-be-used-for-cr-and-national-address"],
    "cr-annual-confirmation": ["what-changed-in-the-new-commercial-register-law", "does-a-saudi-cr-expire", "what-if-cr-confirmation-is-late", "does-the-90-day-rule-cancel-my-cr", "update-cr-after-an-address-change", "do-branches-need-their-own-cr"],
    "balady-office-requirements": ["minimum-office-size-for-balady", "do-i-need-ejar-for-balady", "which-licence-for-an-office-activity", "can-a-virtual-office-be-used-for-cr-and-national-address", "who-files-the-balady-licence", "can-i-get-a-balady-licence-with-a-coworking-desk", "is-a-small-serviced-office-enough-for-balady"],
    "balady-licence": ["minimum-office-size-for-balady", "what-is-a-balady-licence", "do-i-need-ejar-for-balady", "which-licence-for-an-office-activity", "who-files-the-balady-licence", "what-happens-if-my-ejar-contract-expires"],
    "misa-licence-address": ["what-is-a-misa-licence", "can-a-foreign-owned-company-get-an-ejar-contract", "do-gcc-companies-need-a-misa-licence", "apostille-for-saudi-arabia", "do-i-need-to-be-in-saudi-arabia"],
    "virtual-office-vs-office-lease": ["virtual-office-vs-serviced-office-vs-lease-cost", "how-much-does-an-ejar-virtual-office-cost", "virtual-vs-dedicated-office", "what-is-not-included", "can-i-pay-quarterly", "how-to-choose-an-ejar-office-provider-in-riyadh"],
}

def _check():
    keys = {k for k, _, _ in CLUSTERS}
    seen = set()
    for a in ANSWERS:
        assert a["slug"] not in seen, a["slug"]; seen.add(a["slug"])
        assert a["c"] in keys, a["slug"]
        for r in a["rel"]: assert r in BY_SLUG, (a["slug"], r)
    for g, lst in GUIDE_ANSWERS.items():
        for s in lst: assert s in BY_SLUG, (g, s)
_check()
