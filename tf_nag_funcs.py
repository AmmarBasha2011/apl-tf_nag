"""مولّد تلقائياً — مكتبة tf_nag لـ APL.

مكتبة tfnag للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tfnag، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TF_NAG_FUNCS = {
    "تفناج_تزامن_باك_بارس_وبستريم": "tfnag.sync.pack.parse_upstream",
    "تفناج_تزامن_باك_ريبراند": "tfnag.sync.pack.rebrand",
    "تفناج_تزامن_باك_ميرج": "tfnag.sync.pack.merge",
    "تفناج_تزامن_بروفيدير_برون": "tfnag.sync.provider.prune",
    "تفناج_تزامن_بروفيدير_ديف": "tfnag.sync.provider.diff",
    "تفناج_تزامن_بروفيدير_وانتيد_ريساورك_أنواع": "tfnag.sync.provider.wanted_resource_types",
    "تفناج_تزامن_رونتيميس_بارس_رونتيميس": "tfnag.sync.runtimes.parse_runtimes",
    "تفناج_تزامن_رونتيميس_ديف": "tfnag.sync.runtimes.diff",
    "تفناج_تزامن_ريبورت_تزامن_ريبورت": "tfnag.sync.report.SyncReport",
    "تفناج_تزامن_ريبورت_تزامن_ريبورت_ماركدون": "tfnag.sync.report.SyncReport.markdown",
    "تفناج_تزامن_ريبورت_ماركدون": "tfnag.sync.report.markdown",
    "تفناج_جراف_ريساورك_جراف": "tfnag.graph.ResourceGraph",
    "تفناج_جراف_ريساورك_جراف_بوليسي_دوكومينتس_فور": "tfnag.graph.ResourceGraph.policy_documents_for",
    "تفناج_جراف_ريساورك_جراف_ريفيريرس": "tfnag.graph.ResourceGraph.referrers",
    "تفناج_جراف_ريساورك_جراف_ريفيرينسيس": "tfnag.graph.ResourceGraph.references",
    "تفناج_جراف_ريساورك_جراف_كومبانيونس": "tfnag.graph.ResourceGraph.companions",
    "تفناج_روليس_ابسينك_روليس_اسك_3": "tfnag.rules.appsync.rules.asc3",
    "تفناج_روليس_ابيجو_روليس_ابيج_1": "tfnag.rules.apigw.rules.apig1",
    "تفناج_روليس_ابيجو_روليس_ابيج_2": "tfnag.rules.apigw.rules.apig2",
    "تفناج_روليس_ابيجو_روليس_ابيج_3": "tfnag.rules.apigw.rules.apig3",
    "تفناج_روليس_ابيجو_روليس_ابيج_4": "tfnag.rules.apigw.rules.apig4",
    "تفناج_روليس_ابيجو_روليس_ابيج_6": "tfnag.rules.apigw.rules.apig6",
    "تفناج_روليس_اوتوسكالينج_روليس_اس_1": "tfnag.rules.autoscaling.rules.as1",
    "تفناج_روليس_اوتوسكالينج_روليس_اس_2": "tfnag.rules.autoscaling.rules.as2",
    "تفناج_روليس_اوتوسكالينج_روليس_اس_3": "tfnag.rules.autoscaling.rules.as3",
    "تفناج_روليس_تيميستريم_روليس_تس_3": "tfnag.rules.timestream.rules.ts3",
    "تفناج_روليس_جلوي_روليس_جل_1": "tfnag.rules.glue.rules.gl1",
    "تفناج_روليس_جلوي_روليس_جل_3": "tfnag.rules.glue.rules.gl3",
    "تفناج_روليس_دوكومينتدب_روليس_دوك_1": "tfnag.rules.documentdb.rules.doc1",
    "تفناج_روليس_دوكومينتدب_روليس_دوك_2": "tfnag.rules.documentdb.rules.doc2",
    "تفناج_روليس_دوكومينتدب_روليس_دوك_3": "tfnag.rules.documentdb.rules.doc3",
    "تفناج_روليس_دوكومينتدب_روليس_دوك_4": "tfnag.rules.documentdb.rules.doc4",
    "تفناج_روليس_دوكومينتدب_روليس_دوك_5": "tfnag.rules.documentdb.rules.doc5",
    "تفناج_روليس_دينامودب_روليس_دب_3": "tfnag.rules.dynamodb.rules.ddb3",
    "تفناج_روليس_دينامودب_روليس_دب_4": "tfnag.rules.dynamodb.rules.ddb4",
    "تفناج_روليس_ردس_روليس_ردس_10": "tfnag.rules.rds.rules.rds10",
    "تفناج_روليس_ردس_روليس_ردس_11": "tfnag.rules.rds.rules.rds11",
    "تفناج_روليس_ردس_روليس_ردس_13": "tfnag.rules.rds.rules.rds13",
    "تفناج_روليس_ردس_روليس_ردس_14": "tfnag.rules.rds.rules.rds14",
    "تفناج_روليس_ردس_روليس_ردس_16": "tfnag.rules.rds.rules.rds16",
    "تفناج_روليس_ردس_روليس_ردس_2": "tfnag.rules.rds.rules.rds2",
    "تفناج_روليس_ردس_روليس_ردس_3": "tfnag.rules.rds.rules.rds3",
    "تفناج_روليس_ردس_روليس_ردس_6": "tfnag.rules.rds.rules.rds6",
    "تفناج_روليس_ردس_روليس_ردس_8": "tfnag.rules.rds.rules.rds8",
    "تفناج_روليس_ردس_روليس_ينجين": "tfnag.rules.rds.rules.engine",
    "تفناج_روليس_ريدشيفت_روليس_رس_1": "tfnag.rules.redshift.rules.rs1",
    "تفناج_روليس_ريدشيفت_روليس_رس_10": "tfnag.rules.redshift.rules.rs10",
    "تفناج_روليس_ريدشيفت_روليس_رس_11": "tfnag.rules.redshift.rules.rs11",
    "تفناج_روليس_ريدشيفت_روليس_رس_2": "tfnag.rules.redshift.rules.rs2",
    "تفناج_روليس_ريدشيفت_روليس_رس_3": "tfnag.rules.redshift.rules.rs3",
    "تفناج_روليس_ريدشيفت_روليس_رس_4": "tfnag.rules.redshift.rules.rs4",
    "تفناج_روليس_ريدشيفت_روليس_رس_5": "tfnag.rules.redshift.rules.rs5",
    "تفناج_روليس_ريدشيفت_روليس_رس_6": "tfnag.rules.redshift.rules.rs6",
    "تفناج_روليس_ريدشيفت_روليس_رس_8": "tfnag.rules.redshift.rules.rs8",
    "تفناج_روليس_ريدشيفت_روليس_رس_9": "tfnag.rules.redshift.rules.rs9",
    "تفناج_روليس_س_3_روليس_س_1": "tfnag.rules.s3.rules.s1",
    "تفناج_روليس_س_3_روليس_س_10": "tfnag.rules.s3.rules.s10",
    "تفناج_روليس_س_3_روليس_س_2": "tfnag.rules.s3.rules.s2",
    "تفناج_روليس_س_3_روليس_س_5": "tfnag.rules.s3.rules.s5",
    "تفناج_روليس_ساجيماكير_روليس_سم_1": "tfnag.rules.sagemaker.rules.sm1",
    "تفناج_روليس_ساجيماكير_روليس_سم_2": "tfnag.rules.sagemaker.rules.sm2",
    "تفناج_روليس_ساجيماكير_روليس_سم_3": "tfnag.rules.sagemaker.rules.sm3",
    "تفناج_روليس_ستيبفونكتيونس_روليس_سف_1": "tfnag.rules.stepfunctions.rules.sf1",
    "تفناج_روليس_ستيبفونكتيونس_روليس_سف_2": "tfnag.rules.stepfunctions.rules.sf2",
    "تفناج_روليس_سيكريتسماناجير_روليس_سمج_4": "tfnag.rules.secretsmanager.rules.smg4",
    "تفناج_روليس_كلاود_9_روليس_ك_91": "tfnag.rules.cloud9.rules.c91",
    "تفناج_روليس_كلاودفرونت_روليس_كفر_1": "tfnag.rules.cloudfront.rules.cfr1",
    "تفناج_روليس_كلاودفرونت_روليس_كفر_2": "tfnag.rules.cloudfront.rules.cfr2",
    "تفناج_روليس_كلاودفرونت_روليس_كفر_3": "tfnag.rules.cloudfront.rules.cfr3",
    "تفناج_روليس_كلاودفرونت_روليس_كفر_4": "tfnag.rules.cloudfront.rules.cfr4",
    "تفناج_روليس_كلاودفرونت_روليس_كفر_5": "tfnag.rules.cloudfront.rules.cfr5",
    "تفناج_روليس_كلاودفرونت_روليس_كفر_7": "tfnag.rules.cloudfront.rules.cfr7",
    "تفناج_روليس_كوجنيتو_روليس_كوج_1": "tfnag.rules.cognito.rules.cog1",
    "تفناج_روليس_كوجنيتو_روليس_كوج_2": "tfnag.rules.cognito.rules.cog2",
    "تفناج_روليس_كوجنيتو_روليس_كوج_4": "tfnag.rules.cognito.rules.cog4",
    "تفناج_روليس_كوجنيتو_روليس_كوج_7": "tfnag.rules.cognito.rules.cog7",
    "تفناج_روليس_كوجنيتو_روليس_كوج_8": "tfnag.rules.cognito.rules.cog8",
    "تفناج_روليس_كوديبويلد_روليس_كب_4": "tfnag.rules.codebuild.rules.cb4",
    "تفناج_روليس_كوديبويلد_روليس_كب_5": "tfnag.rules.codebuild.rules.cb5",
    "تفناج_روليس_كومون_أي_ونكنون": "tfnag.rules.common.any_unknown",
    "تفناج_روليس_كومون_بوليسي_بوديس": "tfnag.rules.common.policy_bodies",
    "تفناج_روليس_كومون_تشيك": "tfnag.rules.common.check",
    "تفناج_روليس_كومون_جسون_قيمة": "tfnag.rules.common.json_value",
    "تفناج_روليس_كومون_جسون_نص": "tfnag.rules.common.json_text",
    "تفناج_روليس_كومون_دوكومينتس": "tfnag.rules.common.documents",
    "تفناج_روليس_كومون_ريكويريد": "tfnag.rules.common.required",
    "تفناج_روليس_كومون_ستاتيمينتس": "tfnag.rules.common.statements",
    "تفناج_روليس_كومون_سيكور_ترانسبورت_بوليسي": "tfnag.rules.common.secure_transport_policy",
    "تفناج_روليس_كومون_نص": "tfnag.rules.common.text",
    "تفناج_روليس_كومون_ونكنون_قيمة": "tfnag.rules.common.unknown_value",
    "تفناج_روليس_كومون_ويلدكارد_بوليسي": "tfnag.rules.common.wildcard_policy",
    "تفناج_روليس_كويكسيغت_روليس_قس_1": "tfnag.rules.quicksight.rules.qs1",
    "تفناج_روليس_كينيسيس_روليس_كدا_3": "tfnag.rules.kinesis.rules.kda3",
    "تفناج_روليس_كينيسيس_روليس_كدس_1": "tfnag.rules.kinesis.rules.kds1",
    "تفناج_روليس_كينيسيس_روليس_كدس_3": "tfnag.rules.kinesis.rules.kds3",
    "تفناج_روليس_كينيسيس_روليس_كدف_1": "tfnag.rules.kinesis.rules.kdf1",
    "تفناج_روليس_لامبدا_روليس_لامبدا_لاتيست": "tfnag.rules.lambda_rules.lambda_latest",
    "تفناج_روليس_ليكس_روليس_ليكس_4": "tfnag.rules.lex.rules.lex4",
    "تفناج_روليس_مسك_روليس_مسك_2": "tfnag.rules.msk.rules.msk2",
    "تفناج_روليس_مسك_روليس_مسك_3": "tfnag.rules.msk.rules.msk3",
    "تفناج_روليس_مسك_روليس_مسك_6": "tfnag.rules.msk.rules.msk6",
    "تفناج_روليس_ميدياستور_روليس_مس_3": "tfnag.rules.mediastore.rules.ms3",
    "تفناج_روليس_ميدياستور_روليس_مس_7": "tfnag.rules.mediastore.rules.ms7",
    "تفناج_روليس_ميساجينج_روليس_سقس_2": "tfnag.rules.messaging.rules.sqs2",
    "تفناج_روليس_ميساجينج_روليس_سقس_3": "tfnag.rules.messaging.rules.sqs3",
    "تفناج_روليس_ميساجينج_روليس_سقس_4": "tfnag.rules.messaging.rules.sqs4",
    "تفناج_روليس_ميساجينج_روليس_سنس_3": "tfnag.rules.messaging.rules.sns3",
    "تفناج_روليس_نيبتون_روليس_ن_1": "tfnag.rules.neptune.rules.n1",
    "تفناج_روليس_نيبتون_روليس_ن_2": "tfnag.rules.neptune.rules.n2",
    "تفناج_روليس_نيبتون_روليس_ن_3": "tfnag.rules.neptune.rules.n3",
    "تفناج_روليس_نيبتون_روليس_ن_4": "tfnag.rules.neptune.rules.n4",
    "تفناج_روليس_نيبتون_روليس_ن_5": "tfnag.rules.neptune.rules.n5",
    "تفناج_روليس_نيتورك_روليس_فبك_3": "tfnag.rules.network.rules.vpc3",
    "تفناج_روليس_نيتورك_روليس_فبك_7": "tfnag.rules.network.rules.vpc7",
    "تفناج_روليس_نيتورك_روليس_كمس_5": "tfnag.rules.network.rules.kms5",
    "تفناج_روليس_نيتورك_روليس_يفس_1": "tfnag.rules.network.rules.efs1",
    "تفناج_روليس_وبينسيرتش_روليس_وس_1": "tfnag.rules.opensearch.rules.os1",
    "تفناج_روليس_وبينسيرتش_روليس_وس_2": "tfnag.rules.opensearch.rules.os2",
    "تفناج_روليس_وبينسيرتش_روليس_وس_3": "tfnag.rules.opensearch.rules.os3",
    "تفناج_روليس_وبينسيرتش_روليس_وس_4": "tfnag.rules.opensearch.rules.os4",
    "تفناج_روليس_وبينسيرتش_روليس_وس_5": "tfnag.rules.opensearch.rules.os5",
    "تفناج_روليس_وبينسيرتش_روليس_وس_7": "tfnag.rules.opensearch.rules.os7",
    "تفناج_روليس_وبينسيرتش_روليس_وس_8": "tfnag.rules.opensearch.rules.os8",
    "تفناج_روليس_وبينسيرتش_روليس_وس_9": "tfnag.rules.opensearch.rules.os9",
    "تفناج_روليس_يام_روليس_يام_4": "tfnag.rules.iam.rules.iam4",
    "تفناج_روليس_يام_روليس_يام_5": "tfnag.rules.iam.rules.iam5",
    "تفناج_روليس_يفينتبريدج_روليس_يفب_1": "tfnag.rules.eventbridge.rules.evb1",
    "تفناج_روليس_يك_2_روليس_يك_23": "tfnag.rules.ec2.rules.ec23",
    "تفناج_روليس_يك_2_روليس_يك_26": "tfnag.rules.ec2.rules.ec26",
    "تفناج_روليس_يك_2_روليس_يك_27": "tfnag.rules.ec2.rules.ec27",
    "تفناج_روليس_يك_2_روليس_يك_28": "tfnag.rules.ec2.rules.ec28",
    "تفناج_روليس_يك_2_روليس_يك_29": "tfnag.rules.ec2.rules.ec29",
    "تفناج_روليس_يك_2_روليس_ينجريس_روليس": "tfnag.rules.ec2.rules.ingress_rules",
    "تفناج_روليس_يكر_روليس_يكر_1": "tfnag.rules.ecr.rules.ecr1",
    "تفناج_روليس_يكس_روليس_يكس_1": "tfnag.rules.eks.rules.eks1",
    "تفناج_روليس_يكس_روليس_يكس_2": "tfnag.rules.ecs.rules.ecs2",
    "تفناج_روليس_يكس_روليس_يكس_2_2": "tfnag.rules.eks.rules.eks2",
    "تفناج_روليس_يكس_روليس_يكس_4": "tfnag.rules.ecs.rules.ecs4",
    "تفناج_روليس_يكس_روليس_يكس_7": "tfnag.rules.ecs.rules.ecs7",
    "تفناج_روليس_يلاستيكاتش_روليس_ايك_1": "tfnag.rules.elasticache.rules.aec1",
    "تفناج_روليس_يلاستيكاتش_روليس_ايك_3": "tfnag.rules.elasticache.rules.aec3",
    "تفناج_روليس_يلاستيكاتش_روليس_ايك_4": "tfnag.rules.elasticache.rules.aec4",
    "تفناج_روليس_يلاستيكاتش_روليس_ايك_5": "tfnag.rules.elasticache.rules.aec5",
    "تفناج_روليس_يلاستيكاتش_روليس_ايك_6": "tfnag.rules.elasticache.rules.aec6",
    "تفناج_روليس_يلاستيكبينستالك_روليس_يب_1": "tfnag.rules.elasticbeanstalk.rules.eb1",
    "تفناج_روليس_يلاستيكبينستالك_روليس_يب_3": "tfnag.rules.elasticbeanstalk.rules.eb3",
    "تفناج_روليس_يلاستيكبينستالك_روليس_يب_4": "tfnag.rules.elasticbeanstalk.rules.eb4",
    "تفناج_روليس_يلب_روليس_ليستينيرس": "tfnag.rules.elb.rules.listeners",
    "تفناج_روليس_يلب_روليس_يلب_1": "tfnag.rules.elb.rules.elb1",
    "تفناج_روليس_يلب_روليس_يلب_2": "tfnag.rules.elb.rules.elb2",
    "تفناج_روليس_يلب_روليس_يلب_3": "tfnag.rules.elb.rules.elb3",
    "تفناج_روليس_يلب_روليس_يلب_4": "tfnag.rules.elb.rules.elb4",
    "تفناج_روليس_يلب_روليس_يلب_5": "tfnag.rules.elb.rules.elb5",
    "تفناج_روليس_يمر_روليس_يمر_2": "tfnag.rules.emr.rules.emr2",
    "تفناج_روليس_يمر_روليس_يمر_4": "tfnag.rules.emr.rules.emr4",
    "تفناج_روليس_يمر_روليس_يمر_5": "tfnag.rules.emr.rules.emr5",
    "تفناج_روليس_يمر_روليس_يمر_6": "tfnag.rules.emr.rules.emr6",
    "تفناج_ريبورتيرس_ريندير": "tfnag.reporters.render",
    "تفناج_ريبورتيرس_يكسيت_كود": "tfnag.reporters.exit_code",
    "تفناج_ريجيستري_ديسكوفير": "tfnag.registry.discover",
    "تفناج_ريجيستري_رول": "tfnag.registry.Rule",
    "تفناج_ريجيستري_رول_2": "tfnag.registry.rule",
    "تفناج_ريجيستري_ستاتوس": "tfnag.registry.status",
    "تفناج_ريجيستري_سيد_ينفينتوري": "tfnag.registry.seed_inventory",
    "تفناج_ستشيما_حمّل_ستشيما": "tfnag.schema.load_schema",
    "تفناج_ستشيما_فاليدات_رول_ميتاداتا": "tfnag.schema.validate_rule_metadata",
    "تفناج_ستشيما_مسار_يكسيستس": "tfnag.schema.path_exists",
    "تفناج_سوبريسيونس_ادريس_مطابقات": "tfnag.suppressions.address_matches",
    "تفناج_سوبريسيونس_حمّل_سوبريسيونس": "tfnag.suppressions.load_suppressions",
    "تفناج_سوبريسيونس_ديد_سوبريسيونس": "tfnag.suppressions.dead_suppressions",
    "تفناج_سوبريسيونس_سوبريسيون_إعداد_خطأ": "tfnag.suppressions.SuppressionConfigError",
    "تفناج_سوبريسيونس_سوبريسيون_ستاتوس": "tfnag.suppressions.suppression_status",
    "تفناج_سوبريسيونس_سوبريسيون_فور": "tfnag.suppressions.suppression_for",
    "تفناج_سوبريسيونس_سوبريسيون_مسار": "tfnag.suppressions.suppression_path",
    "تفناج_كلي_بارسير": "tfnag.cli.parser",
    "تفناج_كلي_مين": "tfnag.cli.main",
    "تفناج_لودير_بلان_حمّل_خطأ": "tfnag.loader.PlanLoadError",
    "تفناج_لودير_حمّل_بلان": "tfnag.loader.load_plan",
    "تفناج_لودير_حمّل_دوكومينت": "tfnag.loader.load_document",
    "تفناج_موديل_ريساورك": "tfnag.model.Resource",
    "تفناج_موديل_ريساورك_جلب": "tfnag.model.Resource.get",
    "تفناج_موديل_ريساورك_هل_كونفيجوريد": "tfnag.model.Resource.is_configured",
    "تفناج_موديل_ريساورك_يملك_ونكنون": "tfnag.model.Resource.has_unknown",
    "تفناج_موديل_فيندينج": "tfnag.model.Finding",
    "تفناج_موديل_فيندينج_اس_قاموس": "tfnag.model.Finding.as_dict",
    "تفناج_موديل_كومبليانك": "tfnag.model.Compliance",
    "تفناج_موديل_ليفيل": "tfnag.model.Level",
    "تفناج_موديل_نورماليز_ادريس": "tfnag.model.normalize_address",
    "تفناج_ينجين_سكان": "tfnag.engine.scan",
    "تفناج_ينجين_كونتيكست": "tfnag.engine.Context",
}

TF_NAG_CONSTS = {
    "تفناج_تزامن_باك_ساورك_URL": "tfnag.sync.pack.SOURCE_URL",
    "تفناج_تزامن_باك_ماركير": "tfnag.sync.pack.MARKER",
    "تفناج_تزامن_باك_مينيموم_RULES": "tfnag.sync.pack.MINIMUM_RULES",
    "تفناج_تزامن_بروفيدير_بروفيدير": "tfnag.sync.provider.PROVIDER",
    "تفناج_تزامن_رونتيميس_OS_ONLY_فاميلي": "tfnag.sync.runtimes.OS_ONLY_FAMILY",
    "تفناج_تزامن_رونتيميس_ساورك_URL": "tfnag.sync.runtimes.SOURCE_URL",
    "تفناج_تزامن_رونتيميس_سيكتيون_END": "tfnag.sync.runtimes.SECTION_END",
    "تفناج_تزامن_رونتيميس_سيكتيون_START": "tfnag.sync.runtimes.SECTION_START",
    "تفناج_تزامن_رونتيميس_كومبيليد_فاميلي": "tfnag.sync.runtimes.COMPILED_FAMILY",
    "تفناج_سوبريسيونس_إعداد_ERROR_EXIT": "tfnag.suppressions.CONFIG_ERROR_EXIT",
    "تفناج_كلي_إعداد_ERROR_EXIT": "tfnag.cli.CONFIG_ERROR_EXIT",
    "تفناج_موديل_كومبليانك_NON_كومبليانت": "tfnag.model.Compliance.NON_COMPLIANT",
    "تفناج_موديل_كومبليانك_NOT_ابليكابل": "tfnag.model.Compliance.NOT_APPLICABLE",
    "تفناج_موديل_كومبليانك_كومبليانت": "tfnag.model.Compliance.COMPLIANT",
    "تفناج_موديل_كومبليانك_ونكنون": "tfnag.model.Compliance.UNKNOWN",
    "تفناج_موديل_ليفيل_ERROR": "tfnag.model.Level.ERROR",
    "تفناج_موديل_ليفيل_WARN": "tfnag.model.Level.WARN",
}

IMPORT_MODULES = ['tfnag', 'tfnag.cli', 'tfnag.engine', 'tfnag.graph', 'tfnag.loader', 'tfnag.model', 'tfnag.registry', 'tfnag.reporters', 'tfnag.rules.apigw.rules', 'tfnag.rules.appsync.rules', 'tfnag.rules.autoscaling.rules', 'tfnag.rules.cloud9.rules', 'tfnag.rules.cloudfront.rules', 'tfnag.rules.codebuild.rules', 'tfnag.rules.cognito.rules', 'tfnag.rules.common', 'tfnag.rules.documentdb.rules', 'tfnag.rules.dynamodb.rules', 'tfnag.rules.ec2.rules', 'tfnag.rules.ecr.rules', 'tfnag.rules.ecs.rules', 'tfnag.rules.eks.rules', 'tfnag.rules.elasticache.rules', 'tfnag.rules.elasticbeanstalk.rules', 'tfnag.rules.elb.rules', 'tfnag.rules.emr.rules', 'tfnag.rules.eventbridge.rules', 'tfnag.rules.glue.rules', 'tfnag.rules.iam.rules', 'tfnag.rules.kinesis.rules', 'tfnag.rules.lambda_rules', 'tfnag.rules.lex.rules', 'tfnag.rules.mediastore.rules', 'tfnag.rules.messaging.rules', 'tfnag.rules.msk.rules', 'tfnag.rules.neptune.rules', 'tfnag.rules.network.rules', 'tfnag.rules.opensearch.rules', 'tfnag.rules.quicksight.rules', 'tfnag.rules.rds.rules', 'tfnag.rules.redshift.rules', 'tfnag.rules.s3.rules', 'tfnag.rules.sagemaker.rules', 'tfnag.rules.secretsmanager.rules', 'tfnag.rules.stepfunctions.rules', 'tfnag.rules.timestream.rules', 'tfnag.schema', 'tfnag.suppressions', 'tfnag.sync.pack', 'tfnag.sync.provider', 'tfnag.sync.report', 'tfnag.sync.runtimes']
IMPORT_CHECK = r"(?<![\w.])(?:tfnag)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TF_NAG_HELP = [
    "# tf_nag - مكتبة tfnag للغة APL",
]

_TF_NAG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tf_nag_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TF_NAG_CONSTS:
        return TF_NAG_CONSTS[word]
    if word in TF_NAG_FUNCS:
        return TF_NAG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TF_NAG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TF_NAG_TOKEN.sub(_tf_nag_replace, text)
