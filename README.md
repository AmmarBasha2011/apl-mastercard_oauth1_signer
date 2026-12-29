Last updated: 2026-12-05

# مكتبة mastercard_oauth1_signer للغة APL

مكتبة oauth1 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oauth1`.

## التثبيت

```
عمار مكتبة تحميل mastercard_oauth1_signer
```

أو من داخل مشروعك:

```apl
استورد oauth1
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oauth1`، فلازم تكون متسطبة:

```
pip install mastercard-oauth1-signer
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 42، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وث_1_اوثينتيكاتيونوتيلس_حمّل_سيجنينج_مفتاح` | `oauth1.authenticationutils.load_signing_key` | دالة |
| `وث_1_سيجنير_O_اوث_سيجنير` | `oauth1.signer.OAuthSigner` | دالة |
| `وث_1_سيجنير_O_اوث_سيجنير_سيجن_ريكويست` | `oauth1.signer.OAuthSigner.sign_request` | دالة |
| `وث_1_سيجنير_ينتيرسيبتور_أضف_سيجنير_لير` | `oauth1.signer_interceptor.add_signer_layer` | دالة |
| `وث_1_سيجنير_ينتيرسيبتور_أضف_سيجنينج_لير` | `oauth1.signer_interceptor.add_signing_layer` | دالة |
| `وث_1_سيجنير_ينتيرسيبتور_جلب_سيجنير_لير` | `oauth1.signer_interceptor.get_signer_layer` | دالة |
| `وث_1_سيجنير_ينتيرسيبتور_جلب_سيجنينج_لير` | `oauth1.signer_interceptor.get_signing_layer` | دالة |
| `وث_1_سيجنير_ينتيرسيبتور_سيجنير_ينتيرسيبتور` | `oauth1.signer_interceptor.SignerInterceptor` | دالة |
| `وث_1_سيجنير_ينتيرسيبتور_سيجنير_ينتيرسيبتور_وث_سيجنينج` | `oauth1.signer_interceptor.SignerInterceptor.oauth_signing` | دالة |
| `وث_1_كوريوتيلس_أساس_64_ينكود` | `oauth1.coreutils.base64_encode` | دالة |
| `وث_1_كوريوتيلس_بيرسينت_ينكود` | `oauth1.coreutils.percent_encode` | دالة |
| `وث_1_كوريوتيلس_جلب_تيميستامب` | `oauth1.coreutils.get_timestamp` | دالة |
| `وث_1_كوريوتيلس_جلب_نونك` | `oauth1.coreutils.get_nonce` | دالة |
| `وث_1_كوريوتيلس_شا_256_ينكود` | `oauth1.coreutils.sha256_encode` | دالة |
| `وث_1_كوريوتيلس_نورماليز_بارامس` | `oauth1.coreutils.normalize_params` | دالة |
| `وث_1_كوريوتيلس_نورماليز_ورل` | `oauth1.coreutils.normalize_url` | دالة |
| `وث_1_كوريوتيلس_ينكود_زوج` | `oauth1.coreutils.encode_pair` | دالة |
| `وث_1_وث_O_اوث` | `oauth1.oauth.OAuth` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس` | `oauth1.oauth.OAuthParameters` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_بوت` | `oauth1.oauth.OAuthParameters.put` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_جلب` | `oauth1.oauth.OAuthParameters.get` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_جلب_أساس_باراميتيرس_قاموس` | `oauth1.oauth.OAuthParameters.get_base_parameters_dict` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_جلب_وث_بودي_هاش` | `oauth1.oauth.OAuthParameters.get_oauth_body_hash` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_جلب_وث_تيميستامب` | `oauth1.oauth.OAuthParameters.get_oauth_timestamp` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_جلب_وث_سيجناتور` | `oauth1.oauth.OAuthParameters.get_oauth_signature` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_جلب_وث_سيجناتور_ميثود` | `oauth1.oauth.OAuthParameters.get_oauth_signature_method` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_جلب_وث_فيرسيون` | `oauth1.oauth.OAuthParameters.get_oauth_version` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_جلب_وث_كونسومير_مفتاح` | `oauth1.oauth.OAuthParameters.get_oauth_consumer_key` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_جلب_وث_نونك` | `oauth1.oauth.OAuthParameters.get_oauth_nonce` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_ضبط_وث_بودي_هاش` | `oauth1.oauth.OAuthParameters.set_oauth_body_hash` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_ضبط_وث_تيميستامب` | `oauth1.oauth.OAuthParameters.set_oauth_timestamp` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_ضبط_وث_سيجناتور` | `oauth1.oauth.OAuthParameters.set_oauth_signature` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_ضبط_وث_سيجناتور_ميثود` | `oauth1.oauth.OAuthParameters.set_oauth_signature_method` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_ضبط_وث_فيرسيون` | `oauth1.oauth.OAuthParameters.set_oauth_version` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_ضبط_وث_كونسومير_مفتاح` | `oauth1.oauth.OAuthParameters.set_oauth_consumer_key` | دالة |
| `وث_1_وث_O_اوث_باراميتيرس_ضبط_وث_نونك` | `oauth1.oauth.OAuthParameters.set_oauth_nonce` | دالة |
| `وث_1_وث_O_اوث_جلب_أساس_نص` | `oauth1.oauth.OAuth.get_base_string` | دالة |
| `وث_1_وث_O_اوث_جلب_اوثوريزاتيون_هيدير` | `oauth1.oauth.OAuth.get_authorization_header` | دالة |
| `وث_1_وث_O_اوث_جلب_وث_باراميتيرس` | `oauth1.oauth.OAuth.get_oauth_parameters` | دالة |
| `وث_1_وث_O_اوث_سيجن_ميساج` | `oauth1.oauth.OAuth.sign_message` | دالة |
| `وث_1_وث_سيجناتور_ميثود` | `oauth1.oauth.SignatureMethod` | دالة |
| `وث_1_وث_يكست_O_اوث_1_RSA` | `oauth1.oauth_ext.OAuth1RSA` | دالة |
| `وث_1_سيجنير_افتراضي_سيجناتور_ميثود` | `oauth1.signer.DEFAULT_SIGNATURE_METHOD` | ثابت |
| `وث_1_سيجنير_ينتيرسيبتور_افتراضي_سيجناتور_ميثود` | `oauth1.signer_interceptor.DEFAULT_SIGNATURE_METHOD` | ثابت |
| `وث_1_وث_O_اوث_EMPTY_نص` | `oauth1.oauth.OAuth.EMPTY_STRING` | ثابت |
| `وث_1_وث_O_اوث_باراميتيرس_OAUTH_BODY_HASH_KEY` | `oauth1.oauth.OAuthParameters.OAUTH_BODY_HASH_KEY` | ثابت |
| `وث_1_وث_O_اوث_باراميتيرس_OAUTH_KEY` | `oauth1.oauth.OAuthParameters.OAUTH_KEY` | ثابت |
| `وث_1_وث_O_اوث_باراميتيرس_OAUTH_NONCE_KEY` | `oauth1.oauth.OAuthParameters.OAUTH_NONCE_KEY` | ثابت |
| `وث_1_وث_O_اوث_باراميتيرس_OAUTH_تيميستامب_KEY` | `oauth1.oauth.OAuthParameters.OAUTH_TIMESTAMP_KEY` | ثابت |
| `وث_1_وث_O_اوث_باراميتيرس_OAUTH_سيجناتور_KEY` | `oauth1.oauth.OAuthParameters.OAUTH_SIGNATURE_KEY` | ثابت |
| `وث_1_وث_O_اوث_باراميتيرس_OAUTH_سيجناتور_ميثود_KEY` | `oauth1.oauth.OAuthParameters.OAUTH_SIGNATURE_METHOD_KEY` | ثابت |
| `وث_1_وث_O_اوث_باراميتيرس_OAUTH_فيرسيون` | `oauth1.oauth.OAuthParameters.OAUTH_VERSION` | ثابت |
| `وث_1_وث_O_اوث_باراميتيرس_OAUTH_كونسومير_KEY` | `oauth1.oauth.OAuthParameters.OAUTH_CONSUMER_KEY` | ثابت |
| `وث_1_وث_O_اوث_باراميتيرس_اوثوريزاتيون` | `oauth1.oauth.OAuthParameters.AUTHORIZATION` | ثابت |
| `وث_1_وث_افتراضي_سيجناتور_ميثود` | `oauth1.oauth.DEFAULT_SIGNATURE_METHOD` | ثابت |
| `وث_1_وث_سيجناتور_ميثود_RSA_PSS_شا256` | `oauth1.oauth.SignatureMethod.RSA_PSS_SHA256` | ثابت |
| `وث_1_وث_سيجناتور_ميثود_RSA_شا256` | `oauth1.oauth.SignatureMethod.RSA_SHA256` | ثابت |
| `وث_1_وث_يكست_افتراضي_سيجناتور_ميثود` | `oauth1.oauth_ext.DEFAULT_SIGNATURE_METHOD` | ثابت |
