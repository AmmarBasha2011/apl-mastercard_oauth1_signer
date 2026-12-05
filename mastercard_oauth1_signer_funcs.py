"""مولّد تلقائياً — مكتبة mastercard_oauth1_signer لـ APL.

مكتبة oauth1 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oauth1، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MASTERCARD_OAUTH1_SIGNER_FUNCS = {
    "وث_1_اوثينتيكاتيونوتيلس_حمّل_سيجنينج_مفتاح": "oauth1.authenticationutils.load_signing_key",
    "وث_1_سيجنير_O_اوث_سيجنير": "oauth1.signer.OAuthSigner",
    "وث_1_سيجنير_O_اوث_سيجنير_سيجن_ريكويست": "oauth1.signer.OAuthSigner.sign_request",
    "وث_1_سيجنير_ينتيرسيبتور_أضف_سيجنير_لير": "oauth1.signer_interceptor.add_signer_layer",
    "وث_1_سيجنير_ينتيرسيبتور_أضف_سيجنينج_لير": "oauth1.signer_interceptor.add_signing_layer",
    "وث_1_سيجنير_ينتيرسيبتور_جلب_سيجنير_لير": "oauth1.signer_interceptor.get_signer_layer",
    "وث_1_سيجنير_ينتيرسيبتور_جلب_سيجنينج_لير": "oauth1.signer_interceptor.get_signing_layer",
    "وث_1_سيجنير_ينتيرسيبتور_سيجنير_ينتيرسيبتور": "oauth1.signer_interceptor.SignerInterceptor",
    "وث_1_سيجنير_ينتيرسيبتور_سيجنير_ينتيرسيبتور_وث_سيجنينج": "oauth1.signer_interceptor.SignerInterceptor.oauth_signing",
    "وث_1_كوريوتيلس_أساس_64_ينكود": "oauth1.coreutils.base64_encode",
    "وث_1_كوريوتيلس_بيرسينت_ينكود": "oauth1.coreutils.percent_encode",
    "وث_1_كوريوتيلس_جلب_تيميستامب": "oauth1.coreutils.get_timestamp",
    "وث_1_كوريوتيلس_جلب_نونك": "oauth1.coreutils.get_nonce",
    "وث_1_كوريوتيلس_شا_256_ينكود": "oauth1.coreutils.sha256_encode",
    "وث_1_كوريوتيلس_نورماليز_بارامس": "oauth1.coreutils.normalize_params",
    "وث_1_كوريوتيلس_نورماليز_ورل": "oauth1.coreutils.normalize_url",
    "وث_1_كوريوتيلس_ينكود_زوج": "oauth1.coreutils.encode_pair",
    "وث_1_وث_O_اوث": "oauth1.oauth.OAuth",
    "وث_1_وث_O_اوث_باراميتيرس": "oauth1.oauth.OAuthParameters",
    "وث_1_وث_O_اوث_باراميتيرس_بوت": "oauth1.oauth.OAuthParameters.put",
    "وث_1_وث_O_اوث_باراميتيرس_جلب": "oauth1.oauth.OAuthParameters.get",
    "وث_1_وث_O_اوث_باراميتيرس_جلب_أساس_باراميتيرس_قاموس": "oauth1.oauth.OAuthParameters.get_base_parameters_dict",
    "وث_1_وث_O_اوث_باراميتيرس_جلب_وث_بودي_هاش": "oauth1.oauth.OAuthParameters.get_oauth_body_hash",
    "وث_1_وث_O_اوث_باراميتيرس_جلب_وث_تيميستامب": "oauth1.oauth.OAuthParameters.get_oauth_timestamp",
    "وث_1_وث_O_اوث_باراميتيرس_جلب_وث_سيجناتور": "oauth1.oauth.OAuthParameters.get_oauth_signature",
    "وث_1_وث_O_اوث_باراميتيرس_جلب_وث_سيجناتور_ميثود": "oauth1.oauth.OAuthParameters.get_oauth_signature_method",
    "وث_1_وث_O_اوث_باراميتيرس_جلب_وث_فيرسيون": "oauth1.oauth.OAuthParameters.get_oauth_version",
    "وث_1_وث_O_اوث_باراميتيرس_جلب_وث_كونسومير_مفتاح": "oauth1.oauth.OAuthParameters.get_oauth_consumer_key",
    "وث_1_وث_O_اوث_باراميتيرس_جلب_وث_نونك": "oauth1.oauth.OAuthParameters.get_oauth_nonce",
    "وث_1_وث_O_اوث_باراميتيرس_ضبط_وث_بودي_هاش": "oauth1.oauth.OAuthParameters.set_oauth_body_hash",
    "وث_1_وث_O_اوث_باراميتيرس_ضبط_وث_تيميستامب": "oauth1.oauth.OAuthParameters.set_oauth_timestamp",
    "وث_1_وث_O_اوث_باراميتيرس_ضبط_وث_سيجناتور": "oauth1.oauth.OAuthParameters.set_oauth_signature",
    "وث_1_وث_O_اوث_باراميتيرس_ضبط_وث_سيجناتور_ميثود": "oauth1.oauth.OAuthParameters.set_oauth_signature_method",
    "وث_1_وث_O_اوث_باراميتيرس_ضبط_وث_فيرسيون": "oauth1.oauth.OAuthParameters.set_oauth_version",
    "وث_1_وث_O_اوث_باراميتيرس_ضبط_وث_كونسومير_مفتاح": "oauth1.oauth.OAuthParameters.set_oauth_consumer_key",
    "وث_1_وث_O_اوث_باراميتيرس_ضبط_وث_نونك": "oauth1.oauth.OAuthParameters.set_oauth_nonce",
    "وث_1_وث_O_اوث_جلب_أساس_نص": "oauth1.oauth.OAuth.get_base_string",
    "وث_1_وث_O_اوث_جلب_اوثوريزاتيون_هيدير": "oauth1.oauth.OAuth.get_authorization_header",
    "وث_1_وث_O_اوث_جلب_وث_باراميتيرس": "oauth1.oauth.OAuth.get_oauth_parameters",
    "وث_1_وث_O_اوث_سيجن_ميساج": "oauth1.oauth.OAuth.sign_message",
    "وث_1_وث_سيجناتور_ميثود": "oauth1.oauth.SignatureMethod",
    "وث_1_وث_يكست_O_اوث_1_RSA": "oauth1.oauth_ext.OAuth1RSA",
}

MASTERCARD_OAUTH1_SIGNER_CONSTS = {
    "وث_1_سيجنير_افتراضي_سيجناتور_ميثود": "oauth1.signer.DEFAULT_SIGNATURE_METHOD",
    "وث_1_سيجنير_ينتيرسيبتور_افتراضي_سيجناتور_ميثود": "oauth1.signer_interceptor.DEFAULT_SIGNATURE_METHOD",
    "وث_1_وث_O_اوث_EMPTY_نص": "oauth1.oauth.OAuth.EMPTY_STRING",
    "وث_1_وث_O_اوث_باراميتيرس_OAUTH_BODY_HASH_KEY": "oauth1.oauth.OAuthParameters.OAUTH_BODY_HASH_KEY",
    "وث_1_وث_O_اوث_باراميتيرس_OAUTH_KEY": "oauth1.oauth.OAuthParameters.OAUTH_KEY",
    "وث_1_وث_O_اوث_باراميتيرس_OAUTH_NONCE_KEY": "oauth1.oauth.OAuthParameters.OAUTH_NONCE_KEY",
    "وث_1_وث_O_اوث_باراميتيرس_OAUTH_تيميستامب_KEY": "oauth1.oauth.OAuthParameters.OAUTH_TIMESTAMP_KEY",
    "وث_1_وث_O_اوث_باراميتيرس_OAUTH_سيجناتور_KEY": "oauth1.oauth.OAuthParameters.OAUTH_SIGNATURE_KEY",
    "وث_1_وث_O_اوث_باراميتيرس_OAUTH_سيجناتور_ميثود_KEY": "oauth1.oauth.OAuthParameters.OAUTH_SIGNATURE_METHOD_KEY",
    "وث_1_وث_O_اوث_باراميتيرس_OAUTH_فيرسيون": "oauth1.oauth.OAuthParameters.OAUTH_VERSION",
    "وث_1_وث_O_اوث_باراميتيرس_OAUTH_كونسومير_KEY": "oauth1.oauth.OAuthParameters.OAUTH_CONSUMER_KEY",
    "وث_1_وث_O_اوث_باراميتيرس_اوثوريزاتيون": "oauth1.oauth.OAuthParameters.AUTHORIZATION",
    "وث_1_وث_افتراضي_سيجناتور_ميثود": "oauth1.oauth.DEFAULT_SIGNATURE_METHOD",
    "وث_1_وث_سيجناتور_ميثود_RSA_PSS_شا256": "oauth1.oauth.SignatureMethod.RSA_PSS_SHA256",
    "وث_1_وث_سيجناتور_ميثود_RSA_شا256": "oauth1.oauth.SignatureMethod.RSA_SHA256",
    "وث_1_وث_يكست_افتراضي_سيجناتور_ميثود": "oauth1.oauth_ext.DEFAULT_SIGNATURE_METHOD",
}

IMPORT_MODULES = ['oauth1', 'oauth1.authenticationutils', 'oauth1.coreutils', 'oauth1.oauth', 'oauth1.oauth_ext', 'oauth1.signer', 'oauth1.signer_interceptor']
IMPORT_CHECK = r"(?<![\w.])(?:oauth1)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MASTERCARD_OAUTH1_SIGNER_HELP = [
    "# mastercard_oauth1_signer - مكتبة oauth1 للغة APL",
]

_MASTERCARD_OAUTH1_SIGNER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mastercard_oauth1_signer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MASTERCARD_OAUTH1_SIGNER_CONSTS:
        return MASTERCARD_OAUTH1_SIGNER_CONSTS[word]
    if word in MASTERCARD_OAUTH1_SIGNER_FUNCS:
        return MASTERCARD_OAUTH1_SIGNER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MASTERCARD_OAUTH1_SIGNER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MASTERCARD_OAUTH1_SIGNER_TOKEN.sub(_mastercard_oauth1_signer_replace, text)
