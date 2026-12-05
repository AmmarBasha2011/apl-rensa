"""مولّد تلقائياً — مكتبة rensa لـ APL.

مكتبة rensa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rensa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RENSA_FUNCS = {
    "رينسا_C_أدنى_هاش": "rensa.CMinHash",
    "رينسا_C_أدنى_هاش_جاكارد": "rensa.CMinHash.jaccard",
    "رينسا_C_أدنى_هاش_حدّث": "rensa.CMinHash.update",
    "رينسا_C_أدنى_هاش_ديجيست": "rensa.CMinHash.digest",
    "رينسا_C_أدنى_هاش_ديجيست_و_64": "rensa.CMinHash.digest_u64",
    "رينسا_C_أدنى_هاش_ديجيستس_64_فروم_توكين_سيتس": "rensa.CMinHash.digests64_from_token_sets",
    "رينسا_C_أدنى_هاش_ديجيستس_64_فروم_توكين_هاش_سيتس": "rensa.CMinHash.digests64_from_token_hash_sets",
    "رينسا_C_أدنى_هاش_ديجيستس_فروم_توكين_سيتس": "rensa.CMinHash.digests_from_token_sets",
    "رينسا_C_أدنى_هاش_ديدوبليكاتور": "rensa.CMinHashDeduplicator",
    "رينسا_C_أدنى_هاش_ديدوبليكاتور_أضف": "rensa.CMinHashDeduplicator.add",
    "رينسا_C_أدنى_هاش_ديدوبليكاتور_أضف_أزواج": "rensa.CMinHashDeduplicator.add_pairs",
    "رينسا_C_أدنى_هاش_ديدوبليكاتور_احذف": "rensa.CMinHashDeduplicator.remove",
    "رينسا_C_أدنى_هاش_ديدوبليكاتور_امسح": "rensa.CMinHashDeduplicator.clear",
    "رينسا_C_أدنى_هاش_ديدوبليكاتور_جلب_دوبليكات_سيتس": "rensa.CMinHashDeduplicator.get_duplicate_sets",
    "رينسا_C_أدنى_هاش_ديدوبليكاتور_جلب_دوبليكاتيس": "rensa.CMinHashDeduplicator.get_duplicates",
    "رينسا_C_أدنى_هاش_ديدوبليكاتور_طول": "rensa.CMinHashDeduplicator.len",
    "رينسا_C_أدنى_هاش_ديدوبليكاتور_هل_دوبليكات": "rensa.CMinHashDeduplicator.is_duplicate",
    "رينسا_C_أدنى_هاش_ديدوبليكاتور_هل_دوبليكات_أزواج": "rensa.CMinHashDeduplicator.is_duplicate_pairs",
    "رينسا_C_أدنى_هاش_ديدوبليكاتور_هل_يمبتي": "rensa.CMinHashDeduplicator.is_empty",
    "رينسا_C_أدنى_هاش_فروم_توكين_سيتس": "rensa.CMinHash.from_token_sets",
    "رينسا_R_أدنى_هاش": "rensa.RMinHash",
    "رينسا_R_أدنى_هاش_LSH": "rensa.RMinHashLSH",
    "رينسا_R_أدنى_هاش_LSH_أدرج": "rensa.RMinHashLSH.insert",
    "رينسا_R_أدنى_هاش_LSH_أدرج_أزواج": "rensa.RMinHashLSH.insert_pairs",
    "رينسا_R_أدنى_هاش_LSH_أدرج_كثير": "rensa.RMinHashLSH.insert_many",
    "رينسا_R_أدنى_هاش_LSH_أدرج_ماتريكس": "rensa.RMinHashLSH.insert_matrix",
    "رينسا_R_أدنى_هاش_LSH_أدرج_ماتريكس_اند_كويري_دوبليكات_أعلام": "rensa.RMinHashLSH.insert_matrix_and_query_duplicate_flags",
    "رينسا_R_أدنى_هاش_LSH_احذف": "rensa.RMinHashLSH.remove",
    "رينسا_R_أدنى_هاش_LSH_جلب_آخر_واحد_شوت_سبارس_فيريفي_باسيس": "rensa.RMinHashLSH.get_last_one_shot_sparse_verify_passes",
    "رينسا_R_أدنى_هاش_LSH_جلب_آخر_واحد_شوت_سبارس_فيريفي_تشيكس": "rensa.RMinHashLSH.get_last_one_shot_sparse_verify_checks",
    "رينسا_R_أدنى_هاش_LSH_جلب_نوم_باندس": "rensa.RMinHashLSH.get_num_bands",
    "رينسا_R_أدنى_هاش_LSH_جلب_نوم_بيرم": "rensa.RMinHashLSH.get_num_perm",
    "رينسا_R_أدنى_هاش_LSH_كويري": "rensa.RMinHashLSH.query",
    "رينسا_R_أدنى_هاش_LSH_كويري_دوبليكات_أعلام": "rensa.RMinHashLSH.query_duplicate_flags",
    "رينسا_R_أدنى_هاش_LSH_كويري_دوبليكات_أعلام_ماتريكس": "rensa.RMinHashLSH.query_duplicate_flags_matrix",
    "رينسا_R_أدنى_هاش_LSH_كويري_دوبليكات_أعلام_ماتريكس_واحد_شوت": "rensa.RMinHashLSH.query_duplicate_flags_matrix_one_shot",
    "رينسا_R_أدنى_هاش_LSH_كويري_كل": "rensa.RMinHashLSH.query_all",
    "رينسا_R_أدنى_هاش_LSH_هل_سيميلار": "rensa.RMinHashLSH.is_similar",
    "رينسا_R_أدنى_هاش_جاكارد": "rensa.RMinHash.jaccard",
    "رينسا_R_أدنى_هاش_حدّث": "rensa.RMinHash.update",
    "رينسا_R_أدنى_هاش_ديجيست": "rensa.RMinHash.digest",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس": "rensa.RMinHashDigestMatrix",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_إلى_بايتات": "rensa.RMinHashDigestMatrix.to_bytes",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_إلى_روس": "rensa.RMinHashDigestMatrix.to_rows",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_جلب_رهو_ساورك_توكين_كاونتس": "rensa.RMinHashDigestMatrix.get_rho_source_token_counts",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_جلب_رهو_سبارس_رو_معدل": "rensa.RMinHashDigestMatrix.get_rho_sparse_row_rate",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_جلب_رهو_سبارس_وكوبانسي_ثريشولد": "rensa.RMinHashDigestMatrix.get_rho_sparse_occupancy_threshold",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_جلب_رهو_نون_يمبتي_كاونتس": "rensa.RMinHashDigestMatrix.get_rho_non_empty_counts",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_جلب_نوم_بيرم": "rensa.RMinHashDigestMatrix.get_num_perm",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_روس_عند": "rensa.RMinHashDigestMatrix.rows_at",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_طول": "rensa.RMinHashDigestMatrix.len",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_توكين_بيت_سيتس": "rensa.RMinHash.digest_matrix_from_token_byte_sets",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_توكين_سيتس": "rensa.RMinHash.digest_matrix_from_token_sets",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_توكين_سيتس_رهو": "rensa.RMinHash.digest_matrix_from_token_sets_rho",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_توكين_هاش_سيتس": "rensa.RMinHash.digest_matrix_from_token_hash_sets",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_توكين_هاش_سيتس_رهو": "rensa.RMinHash.digest_matrix_from_token_hash_sets_rho",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_تيكستس": "rensa.RMinHash.digest_matrix_from_texts",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_فلات_توكين_هاشيس": "rensa.RMinHash.digest_matrix_from_flat_token_hashes",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_فلات_توكين_هاشيس_رهو": "rensa.RMinHash.digest_matrix_from_flat_token_hashes_rho",
    "رينسا_R_أدنى_هاش_ديجيست_ماتريكس_هل_يمبتي": "rensa.RMinHashDigestMatrix.is_empty",
    "رينسا_R_أدنى_هاش_ديجيستس_فروم_توكين_سيتس": "rensa.RMinHash.digests_from_token_sets",
    "رينسا_R_أدنى_هاش_ديدوبليكاتور": "rensa.RMinHashDeduplicator",
    "رينسا_R_أدنى_هاش_ديدوبليكاتور_أضف": "rensa.RMinHashDeduplicator.add",
    "رينسا_R_أدنى_هاش_ديدوبليكاتور_أضف_أزواج": "rensa.RMinHashDeduplicator.add_pairs",
    "رينسا_R_أدنى_هاش_ديدوبليكاتور_احذف": "rensa.RMinHashDeduplicator.remove",
    "رينسا_R_أدنى_هاش_ديدوبليكاتور_امسح": "rensa.RMinHashDeduplicator.clear",
    "رينسا_R_أدنى_هاش_ديدوبليكاتور_جلب_دوبليكات_سيتس": "rensa.RMinHashDeduplicator.get_duplicate_sets",
    "رينسا_R_أدنى_هاش_ديدوبليكاتور_جلب_دوبليكاتيس": "rensa.RMinHashDeduplicator.get_duplicates",
    "رينسا_R_أدنى_هاش_ديدوبليكاتور_طول": "rensa.RMinHashDeduplicator.len",
    "رينسا_R_أدنى_هاش_ديدوبليكاتور_هل_دوبليكات": "rensa.RMinHashDeduplicator.is_duplicate",
    "رينسا_R_أدنى_هاش_ديدوبليكاتور_هل_دوبليكات_أزواج": "rensa.RMinHashDeduplicator.is_duplicate_pairs",
    "رينسا_R_أدنى_هاش_ديدوبليكاتور_هل_يمبتي": "rensa.RMinHashDeduplicator.is_empty",
    "رينسا_R_أدنى_هاش_فروم_توكين_سيتس": "rensa.RMinHash.from_token_sets",
    "رينسا_R_أدنى_هاش_هاش_توكين_سيتس": "rensa.RMinHash.hash_token_sets",
}

RENSA_CONSTS = {
    "رينسا_C_أدنى_هاش_الجوريثم_فيرسيون": "rensa.CMinHash.ALGORITHM_VERSION",
    "رينسا_R_أدنى_هاش_الجوريثم_فيرسيون": "rensa.RMinHash.ALGORITHM_VERSION",
}

IMPORT_MODULES = ['rensa']
IMPORT_CHECK = r"(?<![\w.])(?:rensa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RENSA_HELP = [
    "# rensa - مكتبة rensa للغة APL",
]

_RENSA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rensa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RENSA_CONSTS:
        return RENSA_CONSTS[word]
    if word in RENSA_FUNCS:
        return RENSA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RENSA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RENSA_TOKEN.sub(_rensa_replace, text)
