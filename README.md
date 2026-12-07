# مكتبة tf_nag للغة APL

مكتبة tfnag للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tfnag`.

## التثبيت

```
عمار مكتبة تحميل tf_nag
```

أو من داخل مشروعك:

```apl
استورد tfnag
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tfnag`، فلازم تكون متسطبة:

```
pip install tf-nag
```

## الكلمات اللي بتضيفها

**207 عنصراً عربياً** (الدوال: 190، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تفناج_تزامن_باك_بارس_وبستريم` | `tfnag.sync.pack.parse_upstream` | دالة |
| `تفناج_تزامن_باك_ريبراند` | `tfnag.sync.pack.rebrand` | دالة |
| `تفناج_تزامن_باك_ميرج` | `tfnag.sync.pack.merge` | دالة |
| `تفناج_تزامن_بروفيدير_برون` | `tfnag.sync.provider.prune` | دالة |
| `تفناج_تزامن_بروفيدير_ديف` | `tfnag.sync.provider.diff` | دالة |
| `تفناج_تزامن_بروفيدير_وانتيد_ريساورك_أنواع` | `tfnag.sync.provider.wanted_resource_types` | دالة |
| `تفناج_تزامن_رونتيميس_بارس_رونتيميس` | `tfnag.sync.runtimes.parse_runtimes` | دالة |
| `تفناج_تزامن_رونتيميس_ديف` | `tfnag.sync.runtimes.diff` | دالة |
| `تفناج_تزامن_ريبورت_تزامن_ريبورت` | `tfnag.sync.report.SyncReport` | دالة |
| `تفناج_تزامن_ريبورت_تزامن_ريبورت_ماركدون` | `tfnag.sync.report.SyncReport.markdown` | دالة |
| `تفناج_تزامن_ريبورت_ماركدون` | `tfnag.sync.report.markdown` | دالة |
| `تفناج_جراف_ريساورك_جراف` | `tfnag.graph.ResourceGraph` | دالة |
| `تفناج_جراف_ريساورك_جراف_بوليسي_دوكومينتس_فور` | `tfnag.graph.ResourceGraph.policy_documents_for` | دالة |
| `تفناج_جراف_ريساورك_جراف_ريفيريرس` | `tfnag.graph.ResourceGraph.referrers` | دالة |
| `تفناج_جراف_ريساورك_جراف_ريفيرينسيس` | `tfnag.graph.ResourceGraph.references` | دالة |
| `تفناج_جراف_ريساورك_جراف_كومبانيونس` | `tfnag.graph.ResourceGraph.companions` | دالة |
| `تفناج_روليس_ابسينك_روليس_اسك_3` | `tfnag.rules.appsync.rules.asc3` | دالة |
| `تفناج_روليس_ابيجو_روليس_ابيج_1` | `tfnag.rules.apigw.rules.apig1` | دالة |
| `تفناج_روليس_ابيجو_روليس_ابيج_2` | `tfnag.rules.apigw.rules.apig2` | دالة |
| `تفناج_روليس_ابيجو_روليس_ابيج_3` | `tfnag.rules.apigw.rules.apig3` | دالة |
| `تفناج_روليس_ابيجو_روليس_ابيج_4` | `tfnag.rules.apigw.rules.apig4` | دالة |
| `تفناج_روليس_ابيجو_روليس_ابيج_6` | `tfnag.rules.apigw.rules.apig6` | دالة |
| `تفناج_روليس_اوتوسكالينج_روليس_اس_1` | `tfnag.rules.autoscaling.rules.as1` | دالة |
| `تفناج_روليس_اوتوسكالينج_روليس_اس_2` | `tfnag.rules.autoscaling.rules.as2` | دالة |
| `تفناج_روليس_اوتوسكالينج_روليس_اس_3` | `tfnag.rules.autoscaling.rules.as3` | دالة |
| `تفناج_روليس_تيميستريم_روليس_تس_3` | `tfnag.rules.timestream.rules.ts3` | دالة |
| `تفناج_روليس_جلوي_روليس_جل_1` | `tfnag.rules.glue.rules.gl1` | دالة |
| `تفناج_روليس_جلوي_روليس_جل_3` | `tfnag.rules.glue.rules.gl3` | دالة |
| `تفناج_روليس_دوكومينتدب_روليس_دوك_1` | `tfnag.rules.documentdb.rules.doc1` | دالة |
| `تفناج_روليس_دوكومينتدب_روليس_دوك_2` | `tfnag.rules.documentdb.rules.doc2` | دالة |
| `تفناج_روليس_دوكومينتدب_روليس_دوك_3` | `tfnag.rules.documentdb.rules.doc3` | دالة |
| `تفناج_روليس_دوكومينتدب_روليس_دوك_4` | `tfnag.rules.documentdb.rules.doc4` | دالة |
| `تفناج_روليس_دوكومينتدب_روليس_دوك_5` | `tfnag.rules.documentdb.rules.doc5` | دالة |
| `تفناج_روليس_دينامودب_روليس_دب_3` | `tfnag.rules.dynamodb.rules.ddb3` | دالة |
| `تفناج_روليس_دينامودب_روليس_دب_4` | `tfnag.rules.dynamodb.rules.ddb4` | دالة |
| `تفناج_روليس_ردس_روليس_ردس_10` | `tfnag.rules.rds.rules.rds10` | دالة |
| `تفناج_روليس_ردس_روليس_ردس_11` | `tfnag.rules.rds.rules.rds11` | دالة |
| `تفناج_روليس_ردس_روليس_ردس_13` | `tfnag.rules.rds.rules.rds13` | دالة |
| `تفناج_روليس_ردس_روليس_ردس_14` | `tfnag.rules.rds.rules.rds14` | دالة |
| `تفناج_روليس_ردس_روليس_ردس_16` | `tfnag.rules.rds.rules.rds16` | دالة |
| `تفناج_روليس_ردس_روليس_ردس_2` | `tfnag.rules.rds.rules.rds2` | دالة |
| `تفناج_روليس_ردس_روليس_ردس_3` | `tfnag.rules.rds.rules.rds3` | دالة |
| `تفناج_روليس_ردس_روليس_ردس_6` | `tfnag.rules.rds.rules.rds6` | دالة |
| `تفناج_روليس_ردس_روليس_ردس_8` | `tfnag.rules.rds.rules.rds8` | دالة |
| `تفناج_روليس_ردس_روليس_ينجين` | `tfnag.rules.rds.rules.engine` | دالة |
| `تفناج_روليس_ريدشيفت_روليس_رس_1` | `tfnag.rules.redshift.rules.rs1` | دالة |
| `تفناج_روليس_ريدشيفت_روليس_رس_10` | `tfnag.rules.redshift.rules.rs10` | دالة |
| `تفناج_روليس_ريدشيفت_روليس_رس_11` | `tfnag.rules.redshift.rules.rs11` | دالة |
| `تفناج_روليس_ريدشيفت_روليس_رس_2` | `tfnag.rules.redshift.rules.rs2` | دالة |
| `تفناج_روليس_ريدشيفت_روليس_رس_3` | `tfnag.rules.redshift.rules.rs3` | دالة |
| `تفناج_روليس_ريدشيفت_روليس_رس_4` | `tfnag.rules.redshift.rules.rs4` | دالة |
| `تفناج_روليس_ريدشيفت_روليس_رس_5` | `tfnag.rules.redshift.rules.rs5` | دالة |
| `تفناج_روليس_ريدشيفت_روليس_رس_6` | `tfnag.rules.redshift.rules.rs6` | دالة |
| `تفناج_روليس_ريدشيفت_روليس_رس_8` | `tfnag.rules.redshift.rules.rs8` | دالة |
| `تفناج_روليس_ريدشيفت_روليس_رس_9` | `tfnag.rules.redshift.rules.rs9` | دالة |
| `تفناج_روليس_س_3_روليس_س_1` | `tfnag.rules.s3.rules.s1` | دالة |
| `تفناج_روليس_س_3_روليس_س_10` | `tfnag.rules.s3.rules.s10` | دالة |
| `تفناج_روليس_س_3_روليس_س_2` | `tfnag.rules.s3.rules.s2` | دالة |
| `تفناج_روليس_س_3_روليس_س_5` | `tfnag.rules.s3.rules.s5` | دالة |
| `تفناج_روليس_ساجيماكير_روليس_سم_1` | `tfnag.rules.sagemaker.rules.sm1` | دالة |
| `تفناج_روليس_ساجيماكير_روليس_سم_2` | `tfnag.rules.sagemaker.rules.sm2` | دالة |
| `تفناج_روليس_ساجيماكير_روليس_سم_3` | `tfnag.rules.sagemaker.rules.sm3` | دالة |
| `تفناج_روليس_ستيبفونكتيونس_روليس_سف_1` | `tfnag.rules.stepfunctions.rules.sf1` | دالة |
| `تفناج_روليس_ستيبفونكتيونس_روليس_سف_2` | `tfnag.rules.stepfunctions.rules.sf2` | دالة |
| `تفناج_روليس_سيكريتسماناجير_روليس_سمج_4` | `tfnag.rules.secretsmanager.rules.smg4` | دالة |
| `تفناج_روليس_كلاود_9_روليس_ك_91` | `tfnag.rules.cloud9.rules.c91` | دالة |
| `تفناج_روليس_كلاودفرونت_روليس_كفر_1` | `tfnag.rules.cloudfront.rules.cfr1` | دالة |
| `تفناج_روليس_كلاودفرونت_روليس_كفر_2` | `tfnag.rules.cloudfront.rules.cfr2` | دالة |
| `تفناج_روليس_كلاودفرونت_روليس_كفر_3` | `tfnag.rules.cloudfront.rules.cfr3` | دالة |
| `تفناج_روليس_كلاودفرونت_روليس_كفر_4` | `tfnag.rules.cloudfront.rules.cfr4` | دالة |
| `تفناج_روليس_كلاودفرونت_روليس_كفر_5` | `tfnag.rules.cloudfront.rules.cfr5` | دالة |
| `تفناج_روليس_كلاودفرونت_روليس_كفر_7` | `tfnag.rules.cloudfront.rules.cfr7` | دالة |
| `تفناج_روليس_كوجنيتو_روليس_كوج_1` | `tfnag.rules.cognito.rules.cog1` | دالة |
| `تفناج_روليس_كوجنيتو_روليس_كوج_2` | `tfnag.rules.cognito.rules.cog2` | دالة |
| `تفناج_روليس_كوجنيتو_روليس_كوج_4` | `tfnag.rules.cognito.rules.cog4` | دالة |
| `تفناج_روليس_كوجنيتو_روليس_كوج_7` | `tfnag.rules.cognito.rules.cog7` | دالة |
| `تفناج_روليس_كوجنيتو_روليس_كوج_8` | `tfnag.rules.cognito.rules.cog8` | دالة |
| `تفناج_روليس_كوديبويلد_روليس_كب_4` | `tfnag.rules.codebuild.rules.cb4` | دالة |
| `تفناج_روليس_كوديبويلد_روليس_كب_5` | `tfnag.rules.codebuild.rules.cb5` | دالة |
| `تفناج_روليس_كومون_أي_ونكنون` | `tfnag.rules.common.any_unknown` | دالة |
| `تفناج_روليس_كومون_بوليسي_بوديس` | `tfnag.rules.common.policy_bodies` | دالة |
| `تفناج_روليس_كومون_تشيك` | `tfnag.rules.common.check` | دالة |
| `تفناج_روليس_كومون_جسون_قيمة` | `tfnag.rules.common.json_value` | دالة |
| `تفناج_روليس_كومون_جسون_نص` | `tfnag.rules.common.json_text` | دالة |
| `تفناج_روليس_كومون_دوكومينتس` | `tfnag.rules.common.documents` | دالة |
| `تفناج_روليس_كومون_ريكويريد` | `tfnag.rules.common.required` | دالة |
| `تفناج_روليس_كومون_ستاتيمينتس` | `tfnag.rules.common.statements` | دالة |
| `تفناج_روليس_كومون_سيكور_ترانسبورت_بوليسي` | `tfnag.rules.common.secure_transport_policy` | دالة |
| `تفناج_روليس_كومون_نص` | `tfnag.rules.common.text` | دالة |
| `تفناج_روليس_كومون_ونكنون_قيمة` | `tfnag.rules.common.unknown_value` | دالة |
| `تفناج_روليس_كومون_ويلدكارد_بوليسي` | `tfnag.rules.common.wildcard_policy` | دالة |
| `تفناج_روليس_كويكسيغت_روليس_قس_1` | `tfnag.rules.quicksight.rules.qs1` | دالة |
| `تفناج_روليس_كينيسيس_روليس_كدا_3` | `tfnag.rules.kinesis.rules.kda3` | دالة |
| `تفناج_روليس_كينيسيس_روليس_كدس_1` | `tfnag.rules.kinesis.rules.kds1` | دالة |
| `تفناج_روليس_كينيسيس_روليس_كدس_3` | `tfnag.rules.kinesis.rules.kds3` | دالة |
| `تفناج_روليس_كينيسيس_روليس_كدف_1` | `tfnag.rules.kinesis.rules.kdf1` | دالة |
| `تفناج_روليس_لامبدا_روليس_لامبدا_لاتيست` | `tfnag.rules.lambda_rules.lambda_latest` | دالة |
| `تفناج_روليس_ليكس_روليس_ليكس_4` | `tfnag.rules.lex.rules.lex4` | دالة |
| `تفناج_روليس_مسك_روليس_مسك_2` | `tfnag.rules.msk.rules.msk2` | دالة |
| `تفناج_روليس_مسك_روليس_مسك_3` | `tfnag.rules.msk.rules.msk3` | دالة |
| `تفناج_روليس_مسك_روليس_مسك_6` | `tfnag.rules.msk.rules.msk6` | دالة |
| `تفناج_روليس_ميدياستور_روليس_مس_3` | `tfnag.rules.mediastore.rules.ms3` | دالة |
| `تفناج_روليس_ميدياستور_روليس_مس_7` | `tfnag.rules.mediastore.rules.ms7` | دالة |
| `تفناج_روليس_ميساجينج_روليس_سقس_2` | `tfnag.rules.messaging.rules.sqs2` | دالة |
| `تفناج_روليس_ميساجينج_روليس_سقس_3` | `tfnag.rules.messaging.rules.sqs3` | دالة |
| `تفناج_روليس_ميساجينج_روليس_سقس_4` | `tfnag.rules.messaging.rules.sqs4` | دالة |
| `تفناج_روليس_ميساجينج_روليس_سنس_3` | `tfnag.rules.messaging.rules.sns3` | دالة |
| `تفناج_روليس_نيبتون_روليس_ن_1` | `tfnag.rules.neptune.rules.n1` | دالة |
| `تفناج_روليس_نيبتون_روليس_ن_2` | `tfnag.rules.neptune.rules.n2` | دالة |
| `تفناج_روليس_نيبتون_روليس_ن_3` | `tfnag.rules.neptune.rules.n3` | دالة |
| `تفناج_روليس_نيبتون_روليس_ن_4` | `tfnag.rules.neptune.rules.n4` | دالة |
| `تفناج_روليس_نيبتون_روليس_ن_5` | `tfnag.rules.neptune.rules.n5` | دالة |
| `تفناج_روليس_نيتورك_روليس_فبك_3` | `tfnag.rules.network.rules.vpc3` | دالة |
| `تفناج_روليس_نيتورك_روليس_فبك_7` | `tfnag.rules.network.rules.vpc7` | دالة |
| `تفناج_روليس_نيتورك_روليس_كمس_5` | `tfnag.rules.network.rules.kms5` | دالة |
| `تفناج_روليس_نيتورك_روليس_يفس_1` | `tfnag.rules.network.rules.efs1` | دالة |
| `تفناج_روليس_وبينسيرتش_روليس_وس_1` | `tfnag.rules.opensearch.rules.os1` | دالة |
| `تفناج_روليس_وبينسيرتش_روليس_وس_2` | `tfnag.rules.opensearch.rules.os2` | دالة |
| `تفناج_روليس_وبينسيرتش_روليس_وس_3` | `tfnag.rules.opensearch.rules.os3` | دالة |
| `تفناج_روليس_وبينسيرتش_روليس_وس_4` | `tfnag.rules.opensearch.rules.os4` | دالة |
| `تفناج_روليس_وبينسيرتش_روليس_وس_5` | `tfnag.rules.opensearch.rules.os5` | دالة |
| `تفناج_روليس_وبينسيرتش_روليس_وس_7` | `tfnag.rules.opensearch.rules.os7` | دالة |
| `تفناج_روليس_وبينسيرتش_روليس_وس_8` | `tfnag.rules.opensearch.rules.os8` | دالة |
| `تفناج_روليس_وبينسيرتش_روليس_وس_9` | `tfnag.rules.opensearch.rules.os9` | دالة |
| `تفناج_روليس_يام_روليس_يام_4` | `tfnag.rules.iam.rules.iam4` | دالة |
| `تفناج_روليس_يام_روليس_يام_5` | `tfnag.rules.iam.rules.iam5` | دالة |
| `تفناج_روليس_يفينتبريدج_روليس_يفب_1` | `tfnag.rules.eventbridge.rules.evb1` | دالة |
| `تفناج_روليس_يك_2_روليس_يك_23` | `tfnag.rules.ec2.rules.ec23` | دالة |
| `تفناج_روليس_يك_2_روليس_يك_26` | `tfnag.rules.ec2.rules.ec26` | دالة |
| `تفناج_روليس_يك_2_روليس_يك_27` | `tfnag.rules.ec2.rules.ec27` | دالة |
| `تفناج_روليس_يك_2_روليس_يك_28` | `tfnag.rules.ec2.rules.ec28` | دالة |
| `تفناج_روليس_يك_2_روليس_يك_29` | `tfnag.rules.ec2.rules.ec29` | دالة |
| `تفناج_روليس_يك_2_روليس_ينجريس_روليس` | `tfnag.rules.ec2.rules.ingress_rules` | دالة |
| `تفناج_روليس_يكر_روليس_يكر_1` | `tfnag.rules.ecr.rules.ecr1` | دالة |
| `تفناج_روليس_يكس_روليس_يكس_1` | `tfnag.rules.eks.rules.eks1` | دالة |
| `تفناج_روليس_يكس_روليس_يكس_2` | `tfnag.rules.ecs.rules.ecs2` | دالة |
| `تفناج_روليس_يكس_روليس_يكس_2_2` | `tfnag.rules.eks.rules.eks2` | دالة |
| `تفناج_روليس_يكس_روليس_يكس_4` | `tfnag.rules.ecs.rules.ecs4` | دالة |
| `تفناج_روليس_يكس_روليس_يكس_7` | `tfnag.rules.ecs.rules.ecs7` | دالة |
| `تفناج_روليس_يلاستيكاتش_روليس_ايك_1` | `tfnag.rules.elasticache.rules.aec1` | دالة |
| `تفناج_روليس_يلاستيكاتش_روليس_ايك_3` | `tfnag.rules.elasticache.rules.aec3` | دالة |
| `تفناج_روليس_يلاستيكاتش_روليس_ايك_4` | `tfnag.rules.elasticache.rules.aec4` | دالة |
| `تفناج_روليس_يلاستيكاتش_روليس_ايك_5` | `tfnag.rules.elasticache.rules.aec5` | دالة |
| `تفناج_روليس_يلاستيكاتش_روليس_ايك_6` | `tfnag.rules.elasticache.rules.aec6` | دالة |
| `تفناج_روليس_يلاستيكبينستالك_روليس_يب_1` | `tfnag.rules.elasticbeanstalk.rules.eb1` | دالة |
| `تفناج_روليس_يلاستيكبينستالك_روليس_يب_3` | `tfnag.rules.elasticbeanstalk.rules.eb3` | دالة |
| `تفناج_روليس_يلاستيكبينستالك_روليس_يب_4` | `tfnag.rules.elasticbeanstalk.rules.eb4` | دالة |
| `تفناج_روليس_يلب_روليس_ليستينيرس` | `tfnag.rules.elb.rules.listeners` | دالة |
| `تفناج_روليس_يلب_روليس_يلب_1` | `tfnag.rules.elb.rules.elb1` | دالة |
| `تفناج_روليس_يلب_روليس_يلب_2` | `tfnag.rules.elb.rules.elb2` | دالة |
| `تفناج_روليس_يلب_روليس_يلب_3` | `tfnag.rules.elb.rules.elb3` | دالة |
| `تفناج_روليس_يلب_روليس_يلب_4` | `tfnag.rules.elb.rules.elb4` | دالة |
| `تفناج_روليس_يلب_روليس_يلب_5` | `tfnag.rules.elb.rules.elb5` | دالة |
| `تفناج_روليس_يمر_روليس_يمر_2` | `tfnag.rules.emr.rules.emr2` | دالة |
| `تفناج_روليس_يمر_روليس_يمر_4` | `tfnag.rules.emr.rules.emr4` | دالة |
| `تفناج_روليس_يمر_روليس_يمر_5` | `tfnag.rules.emr.rules.emr5` | دالة |
| `تفناج_روليس_يمر_روليس_يمر_6` | `tfnag.rules.emr.rules.emr6` | دالة |
| `تفناج_ريبورتيرس_ريندير` | `tfnag.reporters.render` | دالة |
| `تفناج_ريبورتيرس_يكسيت_كود` | `tfnag.reporters.exit_code` | دالة |
| `تفناج_ريجيستري_ديسكوفير` | `tfnag.registry.discover` | دالة |
| `تفناج_ريجيستري_رول` | `tfnag.registry.Rule` | دالة |
| `تفناج_ريجيستري_رول_2` | `tfnag.registry.rule` | دالة |
| `تفناج_ريجيستري_ستاتوس` | `tfnag.registry.status` | دالة |
| `تفناج_ريجيستري_سيد_ينفينتوري` | `tfnag.registry.seed_inventory` | دالة |
| `تفناج_ستشيما_حمّل_ستشيما` | `tfnag.schema.load_schema` | دالة |
| `تفناج_ستشيما_فاليدات_رول_ميتاداتا` | `tfnag.schema.validate_rule_metadata` | دالة |
| `تفناج_ستشيما_مسار_يكسيستس` | `tfnag.schema.path_exists` | دالة |
| `تفناج_سوبريسيونس_ادريس_مطابقات` | `tfnag.suppressions.address_matches` | دالة |
| `تفناج_سوبريسيونس_حمّل_سوبريسيونس` | `tfnag.suppressions.load_suppressions` | دالة |
| `تفناج_سوبريسيونس_ديد_سوبريسيونس` | `tfnag.suppressions.dead_suppressions` | دالة |
| `تفناج_سوبريسيونس_سوبريسيون_إعداد_خطأ` | `tfnag.suppressions.SuppressionConfigError` | دالة |
| `تفناج_سوبريسيونس_سوبريسيون_ستاتوس` | `tfnag.suppressions.suppression_status` | دالة |
| `تفناج_سوبريسيونس_سوبريسيون_فور` | `tfnag.suppressions.suppression_for` | دالة |
| `تفناج_سوبريسيونس_سوبريسيون_مسار` | `tfnag.suppressions.suppression_path` | دالة |
| `تفناج_كلي_بارسير` | `tfnag.cli.parser` | دالة |
| `تفناج_كلي_مين` | `tfnag.cli.main` | دالة |
| `تفناج_لودير_بلان_حمّل_خطأ` | `tfnag.loader.PlanLoadError` | دالة |
| `تفناج_لودير_حمّل_بلان` | `tfnag.loader.load_plan` | دالة |
| `تفناج_لودير_حمّل_دوكومينت` | `tfnag.loader.load_document` | دالة |
| `تفناج_موديل_ريساورك` | `tfnag.model.Resource` | دالة |
| `تفناج_موديل_ريساورك_جلب` | `tfnag.model.Resource.get` | دالة |
| `تفناج_موديل_ريساورك_هل_كونفيجوريد` | `tfnag.model.Resource.is_configured` | دالة |
| `تفناج_موديل_ريساورك_يملك_ونكنون` | `tfnag.model.Resource.has_unknown` | دالة |
| `تفناج_موديل_فيندينج` | `tfnag.model.Finding` | دالة |
| `تفناج_موديل_فيندينج_اس_قاموس` | `tfnag.model.Finding.as_dict` | دالة |
| `تفناج_موديل_كومبليانك` | `tfnag.model.Compliance` | دالة |
| `تفناج_موديل_ليفيل` | `tfnag.model.Level` | دالة |
| `تفناج_موديل_نورماليز_ادريس` | `tfnag.model.normalize_address` | دالة |
| `تفناج_ينجين_سكان` | `tfnag.engine.scan` | دالة |
| `تفناج_ينجين_كونتيكست` | `tfnag.engine.Context` | دالة |
| `تفناج_تزامن_باك_ساورك_URL` | `tfnag.sync.pack.SOURCE_URL` | ثابت |
| `تفناج_تزامن_باك_ماركير` | `tfnag.sync.pack.MARKER` | ثابت |
| `تفناج_تزامن_باك_مينيموم_RULES` | `tfnag.sync.pack.MINIMUM_RULES` | ثابت |
| `تفناج_تزامن_بروفيدير_بروفيدير` | `tfnag.sync.provider.PROVIDER` | ثابت |
| `تفناج_تزامن_رونتيميس_OS_ONLY_فاميلي` | `tfnag.sync.runtimes.OS_ONLY_FAMILY` | ثابت |
| `تفناج_تزامن_رونتيميس_ساورك_URL` | `tfnag.sync.runtimes.SOURCE_URL` | ثابت |
| `تفناج_تزامن_رونتيميس_سيكتيون_END` | `tfnag.sync.runtimes.SECTION_END` | ثابت |
| `تفناج_تزامن_رونتيميس_سيكتيون_START` | `tfnag.sync.runtimes.SECTION_START` | ثابت |
| `تفناج_تزامن_رونتيميس_كومبيليد_فاميلي` | `tfnag.sync.runtimes.COMPILED_FAMILY` | ثابت |
| `تفناج_سوبريسيونس_إعداد_ERROR_EXIT` | `tfnag.suppressions.CONFIG_ERROR_EXIT` | ثابت |
| `تفناج_كلي_إعداد_ERROR_EXIT` | `tfnag.cli.CONFIG_ERROR_EXIT` | ثابت |
| `تفناج_موديل_كومبليانك_NON_كومبليانت` | `tfnag.model.Compliance.NON_COMPLIANT` | ثابت |
| `تفناج_موديل_كومبليانك_NOT_ابليكابل` | `tfnag.model.Compliance.NOT_APPLICABLE` | ثابت |
| `تفناج_موديل_كومبليانك_كومبليانت` | `tfnag.model.Compliance.COMPLIANT` | ثابت |
| `تفناج_موديل_كومبليانك_ونكنون` | `tfnag.model.Compliance.UNKNOWN` | ثابت |
| `تفناج_موديل_ليفيل_ERROR` | `tfnag.model.Level.ERROR` | ثابت |
| `تفناج_موديل_ليفيل_WARN` | `tfnag.model.Level.WARN` | ثابت |
