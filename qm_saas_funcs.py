"""مولّد تلقائياً — مكتبة qm_saas لـ APL.

مكتبة qm_saas للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qm_saas، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QM_SAAS_FUNCS = {
    "قم_ساس_ابي_كلينت": "qm_saas.api.Client",
    "قم_ساس_ابي_كلينت_أغلق_سيمولاتور": "qm_saas.api.Client.close_simulator",
    "قم_ساس_ابي_كلينت_أغلق_كل_سيمولاتورس": "qm_saas.api.Client.close_all_simulators",
    "قم_ساس_ابي_كلينت_سيسيونس_ورل": "qm_saas.api.Client.sessions_url",
    "قم_ساس_ابي_كلينت_سيمولاتورس_ورل": "qm_saas.api.Client.simulators_url",
    "قم_ساس_ابي_كلينت_فيرسيونس": "qm_saas.api.Client.versions",
    "قم_ساس_ابي_كلينت_فيرسيونس_ورل": "qm_saas.api.Client.versions_url",
    "قم_ساس_ابي_كلينت_لاونتش_سيمولاتور": "qm_saas.api.Client.launch_simulator",
    "قم_ساس_كلينت_QOP_فيرسيون": "qm_saas.client.QOPVersion",
    "قم_ساس_كلينت_فيم_نوع": "qm_saas.client.FemType",
    "قم_ساس_كلينت_قم_ساس": "qm_saas.client.QmSaas",
    "قم_ساس_كلينت_قم_ساس_أغلق_كل": "qm_saas.client.QmSaas.close_all",
    "قم_ساس_كلينت_قم_ساس_سيمولاتور": "qm_saas.client.QmSaas.simulator",
    "قم_ساس_كلينت_قم_ساس_فيرسيونس": "qm_saas.client.QmSaas.versions",
    "قم_ساس_كلينت_قم_ساس_لاتيست_فيرسيون": "qm_saas.client.QmSaas.latest_version",
    "قم_ساس_كلينت_قم_ساس_ينستانك": "qm_saas.client.QmSaasInstance",
    "قم_ساس_كلينت_قم_ساس_ينستانك_أغلق": "qm_saas.client.QmSaasInstance.close",
    "قم_ساس_كلينت_قم_ساس_ينستانك_سباون": "qm_saas.client.QmSaasInstance.spawn",
    "قم_ساس_كلينت_كلوستير_إعداد": "qm_saas.client.ClusterConfig",
    "قم_ساس_كلينت_كلوستير_إعداد_إلى_قاموس": "qm_saas.client.ClusterConfig.to_dict",
    "قم_ساس_كلينت_كلوستير_إعداد_فاليدات": "qm_saas.client.ClusterConfig.validate",
    "قم_ساس_كلينت_كلوستير_إعداد_كونترولير": "qm_saas.client.ClusterConfig.controller",
    "قم_ساس_كلينت_كونترولير_إعداد": "qm_saas.client.ControllerConfig",
    "قم_ساس_كلينت_كونترولير_إعداد_لف_فيمس": "qm_saas.client.ControllerConfig.lf_fems",
    "قم_ساس_كلينت_كونترولير_إعداد_لف_لن_08_فيمس": "qm_saas.client.ControllerConfig.lf_ln08_fems",
    "قم_ساس_كلينت_كونترولير_إعداد_مو_فيمس": "qm_saas.client.ControllerConfig.mw_fems",
}

QM_SAAS_CONSTS = {
}

IMPORT_MODULES = ['qm_saas', 'qm_saas.api', 'qm_saas.client']
IMPORT_CHECK = r"(?<![\w.])(?:qm_saas)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QM_SAAS_HELP = [
    "# qm_saas - مكتبة qm_saas للغة APL",
]

_QM_SAAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qm_saas_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QM_SAAS_CONSTS:
        return QM_SAAS_CONSTS[word]
    if word in QM_SAAS_FUNCS:
        return QM_SAAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QM_SAAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QM_SAAS_TOKEN.sub(_qm_saas_replace, text)
