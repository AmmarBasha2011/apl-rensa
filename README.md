Last updated: 2026-12-05

# مكتبة rensa للغة APL

مكتبة rensa للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rensa`.

## التثبيت

```
عمار مكتبة تحميل rensa
```

أو من داخل مشروعك:

```apl
استورد rensa
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rensa`، فلازم تكون متسطبة:

```
pip install rensa
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 74، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رينسا_C_أدنى_هاش` | `rensa.CMinHash` | دالة |
| `رينسا_C_أدنى_هاش_جاكارد` | `rensa.CMinHash.jaccard` | دالة |
| `رينسا_C_أدنى_هاش_حدّث` | `rensa.CMinHash.update` | دالة |
| `رينسا_C_أدنى_هاش_ديجيست` | `rensa.CMinHash.digest` | دالة |
| `رينسا_C_أدنى_هاش_ديجيست_و_64` | `rensa.CMinHash.digest_u64` | دالة |
| `رينسا_C_أدنى_هاش_ديجيستس_64_فروم_توكين_سيتس` | `rensa.CMinHash.digests64_from_token_sets` | دالة |
| `رينسا_C_أدنى_هاش_ديجيستس_64_فروم_توكين_هاش_سيتس` | `rensa.CMinHash.digests64_from_token_hash_sets` | دالة |
| `رينسا_C_أدنى_هاش_ديجيستس_فروم_توكين_سيتس` | `rensa.CMinHash.digests_from_token_sets` | دالة |
| `رينسا_C_أدنى_هاش_ديدوبليكاتور` | `rensa.CMinHashDeduplicator` | دالة |
| `رينسا_C_أدنى_هاش_ديدوبليكاتور_أضف` | `rensa.CMinHashDeduplicator.add` | دالة |
| `رينسا_C_أدنى_هاش_ديدوبليكاتور_أضف_أزواج` | `rensa.CMinHashDeduplicator.add_pairs` | دالة |
| `رينسا_C_أدنى_هاش_ديدوبليكاتور_احذف` | `rensa.CMinHashDeduplicator.remove` | دالة |
| `رينسا_C_أدنى_هاش_ديدوبليكاتور_امسح` | `rensa.CMinHashDeduplicator.clear` | دالة |
| `رينسا_C_أدنى_هاش_ديدوبليكاتور_جلب_دوبليكات_سيتس` | `rensa.CMinHashDeduplicator.get_duplicate_sets` | دالة |
| `رينسا_C_أدنى_هاش_ديدوبليكاتور_جلب_دوبليكاتيس` | `rensa.CMinHashDeduplicator.get_duplicates` | دالة |
| `رينسا_C_أدنى_هاش_ديدوبليكاتور_طول` | `rensa.CMinHashDeduplicator.len` | دالة |
| `رينسا_C_أدنى_هاش_ديدوبليكاتور_هل_دوبليكات` | `rensa.CMinHashDeduplicator.is_duplicate` | دالة |
| `رينسا_C_أدنى_هاش_ديدوبليكاتور_هل_دوبليكات_أزواج` | `rensa.CMinHashDeduplicator.is_duplicate_pairs` | دالة |
| `رينسا_C_أدنى_هاش_ديدوبليكاتور_هل_يمبتي` | `rensa.CMinHashDeduplicator.is_empty` | دالة |
| `رينسا_C_أدنى_هاش_فروم_توكين_سيتس` | `rensa.CMinHash.from_token_sets` | دالة |
| `رينسا_R_أدنى_هاش` | `rensa.RMinHash` | دالة |
| `رينسا_R_أدنى_هاش_LSH` | `rensa.RMinHashLSH` | دالة |
| `رينسا_R_أدنى_هاش_LSH_أدرج` | `rensa.RMinHashLSH.insert` | دالة |
| `رينسا_R_أدنى_هاش_LSH_أدرج_أزواج` | `rensa.RMinHashLSH.insert_pairs` | دالة |
| `رينسا_R_أدنى_هاش_LSH_أدرج_كثير` | `rensa.RMinHashLSH.insert_many` | دالة |
| `رينسا_R_أدنى_هاش_LSH_أدرج_ماتريكس` | `rensa.RMinHashLSH.insert_matrix` | دالة |
| `رينسا_R_أدنى_هاش_LSH_أدرج_ماتريكس_اند_كويري_دوبليكات_أعلام` | `rensa.RMinHashLSH.insert_matrix_and_query_duplicate_flags` | دالة |
| `رينسا_R_أدنى_هاش_LSH_احذف` | `rensa.RMinHashLSH.remove` | دالة |
| `رينسا_R_أدنى_هاش_LSH_جلب_آخر_واحد_شوت_سبارس_فيريفي_باسيس` | `rensa.RMinHashLSH.get_last_one_shot_sparse_verify_passes` | دالة |
| `رينسا_R_أدنى_هاش_LSH_جلب_آخر_واحد_شوت_سبارس_فيريفي_تشيكس` | `rensa.RMinHashLSH.get_last_one_shot_sparse_verify_checks` | دالة |
| `رينسا_R_أدنى_هاش_LSH_جلب_نوم_باندس` | `rensa.RMinHashLSH.get_num_bands` | دالة |
| `رينسا_R_أدنى_هاش_LSH_جلب_نوم_بيرم` | `rensa.RMinHashLSH.get_num_perm` | دالة |
| `رينسا_R_أدنى_هاش_LSH_كويري` | `rensa.RMinHashLSH.query` | دالة |
| `رينسا_R_أدنى_هاش_LSH_كويري_دوبليكات_أعلام` | `rensa.RMinHashLSH.query_duplicate_flags` | دالة |
| `رينسا_R_أدنى_هاش_LSH_كويري_دوبليكات_أعلام_ماتريكس` | `rensa.RMinHashLSH.query_duplicate_flags_matrix` | دالة |
| `رينسا_R_أدنى_هاش_LSH_كويري_دوبليكات_أعلام_ماتريكس_واحد_شوت` | `rensa.RMinHashLSH.query_duplicate_flags_matrix_one_shot` | دالة |
| `رينسا_R_أدنى_هاش_LSH_كويري_كل` | `rensa.RMinHashLSH.query_all` | دالة |
| `رينسا_R_أدنى_هاش_LSH_هل_سيميلار` | `rensa.RMinHashLSH.is_similar` | دالة |
| `رينسا_R_أدنى_هاش_جاكارد` | `rensa.RMinHash.jaccard` | دالة |
| `رينسا_R_أدنى_هاش_حدّث` | `rensa.RMinHash.update` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست` | `rensa.RMinHash.digest` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس` | `rensa.RMinHashDigestMatrix` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_إلى_بايتات` | `rensa.RMinHashDigestMatrix.to_bytes` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_إلى_روس` | `rensa.RMinHashDigestMatrix.to_rows` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_جلب_رهو_ساورك_توكين_كاونتس` | `rensa.RMinHashDigestMatrix.get_rho_source_token_counts` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_جلب_رهو_سبارس_رو_معدل` | `rensa.RMinHashDigestMatrix.get_rho_sparse_row_rate` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_جلب_رهو_سبارس_وكوبانسي_ثريشولد` | `rensa.RMinHashDigestMatrix.get_rho_sparse_occupancy_threshold` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_جلب_رهو_نون_يمبتي_كاونتس` | `rensa.RMinHashDigestMatrix.get_rho_non_empty_counts` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_جلب_نوم_بيرم` | `rensa.RMinHashDigestMatrix.get_num_perm` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_روس_عند` | `rensa.RMinHashDigestMatrix.rows_at` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_طول` | `rensa.RMinHashDigestMatrix.len` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_توكين_بيت_سيتس` | `rensa.RMinHash.digest_matrix_from_token_byte_sets` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_توكين_سيتس` | `rensa.RMinHash.digest_matrix_from_token_sets` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_توكين_سيتس_رهو` | `rensa.RMinHash.digest_matrix_from_token_sets_rho` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_توكين_هاش_سيتس` | `rensa.RMinHash.digest_matrix_from_token_hash_sets` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_توكين_هاش_سيتس_رهو` | `rensa.RMinHash.digest_matrix_from_token_hash_sets_rho` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_تيكستس` | `rensa.RMinHash.digest_matrix_from_texts` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_فلات_توكين_هاشيس` | `rensa.RMinHash.digest_matrix_from_flat_token_hashes` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_فروم_فلات_توكين_هاشيس_رهو` | `rensa.RMinHash.digest_matrix_from_flat_token_hashes_rho` | دالة |
| `رينسا_R_أدنى_هاش_ديجيست_ماتريكس_هل_يمبتي` | `rensa.RMinHashDigestMatrix.is_empty` | دالة |
| `رينسا_R_أدنى_هاش_ديجيستس_فروم_توكين_سيتس` | `rensa.RMinHash.digests_from_token_sets` | دالة |
| `رينسا_R_أدنى_هاش_ديدوبليكاتور` | `rensa.RMinHashDeduplicator` | دالة |
| `رينسا_R_أدنى_هاش_ديدوبليكاتور_أضف` | `rensa.RMinHashDeduplicator.add` | دالة |
| `رينسا_R_أدنى_هاش_ديدوبليكاتور_أضف_أزواج` | `rensa.RMinHashDeduplicator.add_pairs` | دالة |
| `رينسا_R_أدنى_هاش_ديدوبليكاتور_احذف` | `rensa.RMinHashDeduplicator.remove` | دالة |
| `رينسا_R_أدنى_هاش_ديدوبليكاتور_امسح` | `rensa.RMinHashDeduplicator.clear` | دالة |
| `رينسا_R_أدنى_هاش_ديدوبليكاتور_جلب_دوبليكات_سيتس` | `rensa.RMinHashDeduplicator.get_duplicate_sets` | دالة |
| `رينسا_R_أدنى_هاش_ديدوبليكاتور_جلب_دوبليكاتيس` | `rensa.RMinHashDeduplicator.get_duplicates` | دالة |
| `رينسا_R_أدنى_هاش_ديدوبليكاتور_طول` | `rensa.RMinHashDeduplicator.len` | دالة |
| `رينسا_R_أدنى_هاش_ديدوبليكاتور_هل_دوبليكات` | `rensa.RMinHashDeduplicator.is_duplicate` | دالة |
| `رينسا_R_أدنى_هاش_ديدوبليكاتور_هل_دوبليكات_أزواج` | `rensa.RMinHashDeduplicator.is_duplicate_pairs` | دالة |
| `رينسا_R_أدنى_هاش_ديدوبليكاتور_هل_يمبتي` | `rensa.RMinHashDeduplicator.is_empty` | دالة |
| `رينسا_R_أدنى_هاش_فروم_توكين_سيتس` | `rensa.RMinHash.from_token_sets` | دالة |
| `رينسا_R_أدنى_هاش_هاش_توكين_سيتس` | `rensa.RMinHash.hash_token_sets` | دالة |
| `رينسا_C_أدنى_هاش_الجوريثم_فيرسيون` | `rensa.CMinHash.ALGORITHM_VERSION` | ثابت |
| `رينسا_R_أدنى_هاش_الجوريثم_فيرسيون` | `rensa.RMinHash.ALGORITHM_VERSION` | ثابت |
