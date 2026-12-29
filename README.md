Last updated: 2026-12-17

# مكتبة hickle للغة APL

مكتبة hickle للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hickle`.

## التثبيت

```
عمار مكتبة تحميل hickle
```

أو من داخل مشروعك:

```apl
استورد hickle
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hickle`، فلازم تكون متسطبة:

```
pip install hickle
```

## الكلمات اللي بتضيفها

**174 عنصراً عربياً** (الدوال: 172، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هيكل_فيليو_كلوسيد_ملف_خطأ` | `hickle.fileio.ClosedFileError` | دالة |
| `هيكل_فيليو_ملف_خطأ` | `hickle.fileio.FileError` | دالة |
| `هيكل_فيليو_ملف_وبينير` | `hickle.fileio.file_opener` | دالة |
| `هيكل_فيليو_نوت_يو_أساس_ليك` | `hickle.fileio.not_io_base_like` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_إنشاء_ديكتليك_داتاسيت` | `hickle.loaders.load_builtins.create_dictlike_dataset` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_إنشاء_سكالار_داتاسيت` | `hickle.loaders.load_builtins.create_scalar_dataset` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_إنشاء_سيتليك_داتاسيت` | `hickle.loaders.load_builtins.create_setlike_dataset` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_إنشاء_لاشيء_داتاسيت` | `hickle.loaders.load_builtins.create_none_dataset` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_إنشاء_ليستليك_داتاسيت` | `hickle.loaders.load_builtins.create_listlike_dataset` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_تشيك_يتيرابل_عنصر_نوع` | `hickle.loaders.load_builtins.check_iterable_item_type` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_حمّل_سكالار_داتاسيت` | `hickle.loaders.load_builtins.load_scalar_dataset` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_حمّل_قائمة_داتاسيت` | `hickle.loaders.load_builtins.load_list_dataset` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_حمّل_لاشيء_داتاسيت` | `hickle.loaders.load_builtins.load_none_dataset` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_حمّل_هيكل_4_كس_نص` | `hickle.loaders.load_builtins.load_hickle_4_x_string` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_ضبط_ليك_كونتينير` | `hickle.loaders.load_builtins.SetLikeContainer` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_ضبط_ليك_كونتينير_ألحق` | `hickle.loaders.load_builtins.SetLikeContainer.append` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_ضبط_ليك_كونتينير_كونفيرت` | `hickle.loaders.load_builtins.SetLikeContainer.convert` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_قائمة_ليك_كونتينير` | `hickle.loaders.load_builtins.ListLikeContainer` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_قائمة_ليك_كونتينير_ألحق` | `hickle.loaders.load_builtins.ListLikeContainer.append` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_قائمة_ليك_كونتينير_كونفيرت` | `hickle.loaders.load_builtins.ListLikeContainer.convert` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_قاموس_ليك_كونتينير` | `hickle.loaders.load_builtins.DictLikeContainer` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_قاموس_ليك_كونتينير_ألحق` | `hickle.loaders.load_builtins.DictLikeContainer.append` | دالة |
| `هيكل_لوديرس_حمّل_بويلتينس_قاموس_ليك_كونتينير_كونفيرت` | `hickle.loaders.load_builtins.DictLikeContainer.convert` | دالة |
| `هيكل_لوديرس_حمّل_سيبي_إنشاء_سبارس_داتاسيت` | `hickle.loaders.load_scipy.create_sparse_dataset` | دالة |
| `هيكل_لوديرس_حمّل_سيبي_ريتورن_أول` | `hickle.loaders.load_scipy.return_first` | دالة |
| `هيكل_لوديرس_حمّل_سيبي_سبارس_ماتريكس_كونتينير` | `hickle.loaders.load_scipy.SparseMatrixContainer` | دالة |
| `هيكل_لوديرس_حمّل_سيبي_سبارس_ماتريكس_كونتينير_ألحق` | `hickle.loaders.load_scipy.SparseMatrixContainer.append` | دالة |
| `هيكل_لوديرس_حمّل_سيبي_سبارس_ماتريكس_كونتينير_كونفيرت` | `hickle.loaders.load_scipy.SparseMatrixContainer.convert` | دالة |
| `هيكل_لوديرس_حمّل_نومبي_ND_اري_ليك_كونتينير` | `hickle.loaders.load_numpy.NDArrayLikeContainer` | دالة |
| `هيكل_لوديرس_حمّل_نومبي_ND_اري_ليك_كونتينير_ألحق` | `hickle.loaders.load_numpy.NDArrayLikeContainer.append` | دالة |
| `هيكل_لوديرس_حمّل_نومبي_ND_اري_ليك_كونتينير_كونفيرت` | `hickle.loaders.load_numpy.NDArrayLikeContainer.convert` | دالة |
| `هيكل_لوديرس_حمّل_نومبي_ND_ماسكيد_اري_كونتينير` | `hickle.loaders.load_numpy.NDMaskedArrayContainer` | دالة |
| `هيكل_لوديرس_حمّل_نومبي_ND_ماسكيد_اري_كونتينير_ألحق` | `hickle.loaders.load_numpy.NDMaskedArrayContainer.append` | دالة |
| `هيكل_لوديرس_حمّل_نومبي_ND_ماسكيد_اري_كونتينير_كونفيرت` | `hickle.loaders.load_numpy.NDMaskedArrayContainer.convert` | دالة |
| `هيكل_لوديرس_حمّل_نومبي_إنشاء_نب_اري_داتاسيت` | `hickle.loaders.load_numpy.create_np_array_dataset` | دالة |
| `هيكل_لوديرس_حمّل_نومبي_إنشاء_نب_دتيب` | `hickle.loaders.load_numpy.create_np_dtype` | دالة |
| `هيكل_لوديرس_حمّل_نومبي_إنشاء_نب_سكالار_داتاسيت` | `hickle.loaders.load_numpy.create_np_scalar_dataset` | دالة |
| `هيكل_لوديرس_حمّل_نومبي_إنشاء_نب_ماسكيد_اري_داتاسيت` | `hickle.loaders.load_numpy.create_np_masked_array_dataset` | دالة |
| `هيكل_لوديرس_حمّل_نومبي_حمّل_نب_دتيب_داتاسيت` | `hickle.loaders.load_numpy.load_np_dtype_dataset` | دالة |
| `هيكل_لوديرس_حمّل_نومبي_حمّل_نب_سكالار_داتاسيت` | `hickle.loaders.load_numpy.load_np_scalar_dataset` | دالة |
| `هيكل_لوديرس_حمّل_نومبي_حمّل_نداري_داتاسيت` | `hickle.loaders.load_numpy.load_ndarray_dataset` | دالة |
| `هيكل_لوديرس_حمّل_نومبي_حمّل_نداري_ماسكيد_داتاسيت` | `hickle.loaders.load_numpy.load_ndarray_masked_dataset` | دالة |
| `هيكل_لوكوب_أساس_ماناجير` | `hickle.lookup.BaseManager` | دالة |
| `هيكل_لوكوب_أساس_ماناجير_إنشاء_ماناجير` | `hickle.lookup.BaseManager.create_manager` | دالة |
| `هيكل_لوكوب_أساس_ماناجير_جلب_ماناجير` | `hickle.lookup.BaseManager.get_manager` | دالة |
| `هيكل_لوكوب_إنشاء_بيكليد_داتاسيت` | `hickle.lookup.create_pickled_dataset` | دالة |
| `هيكل_لوكوب_باكاج_يمبورت_دروبيد` | `hickle.lookup.PackageImportDropped` | دالة |
| `هيكل_لوكوب_بيانات_ريكوفيريد_وارنينج` | `hickle.lookup.DataRecoveredWarning` | دالة |
| `هيكل_لوكوب_حمّل_بيكليد_بيانات` | `hickle.lookup.load_pickled_data` | دالة |
| `هيكل_لوكوب_حمّل_نوثينج` | `hickle.lookup.load_nothing` | دالة |
| `هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير` | `hickle.lookup.RestrictedTypeUnpickler` | دالة |
| `هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير_جد_كلاس` | `hickle.lookup.RestrictedTypeUnpickler.find_class` | دالة |
| `هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير_حمّل_بويلد` | `hickle.lookup.RestrictedTypeUnpickler.load_build` | دالة |
| `هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير_حمّل_ريدوك` | `hickle.lookup.RestrictedTypeUnpickler.load_reduce` | دالة |
| `هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير_حمّل_نيوبج` | `hickle.lookup.RestrictedTypeUnpickler.load_newobj` | دالة |
| `هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير_حمّل_نيوبج_يكس` | `hickle.lookup.RestrictedTypeUnpickler.load_newobj_ex` | دالة |
| `هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير_حمّل_وبج` | `hickle.lookup.RestrictedTypeUnpickler.load_obj` | دالة |
| `هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير_حمّل_ينست` | `hickle.lookup.RestrictedTypeUnpickler.load_inst` | دالة |
| `هيكل_لوكوب_ريفيرينك_خطأ` | `hickle.lookup.ReferenceError` | دالة |
| `هيكل_لوكوب_ريفيرينك_ماناجير` | `hickle.lookup.ReferenceManager` | دالة |
| `هيكل_لوكوب_ريفيرينك_ماناجير_إنشاء_ماناجير` | `hickle.lookup.ReferenceManager.create_manager` | دالة |
| `هيكل_لوكوب_ريفيرينك_ماناجير_جلب_روت` | `hickle.lookup.ReferenceManager.get_root` | دالة |
| `هيكل_لوكوب_ريفيرينك_ماناجير_ريسولف_نوع` | `hickle.lookup.ReferenceManager.resolve_type` | دالة |
| `هيكل_لوكوب_ريفيرينك_ماناجير_ستور_نوع` | `hickle.lookup.ReferenceManager.store_type` | دالة |
| `هيكل_لوكوب_ريكوفير_جمّع_كونتينير` | `hickle.lookup.RecoverGroupContainer` | دالة |
| `هيكل_لوكوب_ريكوفير_جمّع_كونتينير_ألحق` | `hickle.lookup.RecoverGroupContainer.append` | دالة |
| `هيكل_لوكوب_ريكوفير_جمّع_كونتينير_صفّي` | `hickle.lookup.RecoverGroupContainer.filter` | دالة |
| `هيكل_لوكوب_ريكوفير_جمّع_كونتينير_كونفيرت` | `hickle.lookup.RecoverGroupContainer.convert` | دالة |
| `هيكل_لوكوب_ريكوفير_كوستوم_داتاسيت` | `hickle.lookup.recover_custom_dataset` | دالة |
| `هيكل_لوكوب_ريكوفيريد_جمّع` | `hickle.lookup.RecoveredGroup` | دالة |
| `هيكل_لوكوب_ريكوفيريد_داتاسيت` | `hickle.lookup.RecoveredDataset` | دالة |
| `هيكل_لوكوب_ساف_حمّل_نوع` | `hickle.lookup.safe_load_type` | دالة |
| `هيكل_لوكوب_ساف_فيكس_لامبدا_وبج_نوع` | `hickle.lookup.safe_fix_lambda_obj_type` | دالة |
| `هيكل_لوكوب_سيرياليزيد_وارنينج` | `hickle.lookup.SerializedWarning` | دالة |
| `هيكل_لوكوب_فرّغ_نوثينج` | `hickle.lookup.dump_nothing` | دالة |
| `هيكل_لوكوب_فيكس_لامبدا_وبج_نوع` | `hickle.lookup.fix_lambda_obj_type` | دالة |
| `هيكل_لوكوب_لودير_ماناجير` | `hickle.lookup.LoaderManager` | دالة |
| `هيكل_لوكوب_لودير_ماناجير_إنشاء_ماناجير` | `hickle.lookup.LoaderManager.create_manager` | دالة |
| `هيكل_لوكوب_لودير_ماناجير_حمّل_لودير` | `hickle.lookup.LoaderManager.load_loader` | دالة |
| `هيكل_لوكوب_لودير_ماناجير_ريجيستير_كلاس` | `hickle.lookup.LoaderManager.register_class` | دالة |
| `هيكل_لوكوب_لودير_ماناجير_ريجيستير_كلاس_استثناء` | `hickle.lookup.LoaderManager.register_class_exclude` | دالة |
| `هيكل_لوكوب_لوكوب_خطأ` | `hickle.lookup.LookupError` | دالة |
| `هيكل_لوكوب_ماناجير_ميتا` | `hickle.lookup.ManagerMeta` | دالة |
| `هيكل_لوكوب_محاولة_ريكوفير_كوستوم` | `hickle.lookup.AttemptRecoverCustom` | دالة |
| `هيكل_لوكوب_موكيد_لامبدا_وارنينج` | `hickle.lookup.MockedLambdaWarning` | دالة |
| `هيكل_لوكوب_نو_كونتينير` | `hickle.lookup.NoContainer` | دالة |
| `هيكل_لوكوب_نو_كونتينير_كونفيرت` | `hickle.lookup.NoContainer.convert` | دالة |
| `هيكل_لوكوب_نود_ريفيرينك` | `hickle.lookup.NodeReference` | دالة |
| `هيكل_لوكوب_نوع_ليجاسي_مرو` | `hickle.lookup.type_legacy_mro` | دالة |
| `هيكل_لوكوب_يكسباند_ريفيرينك_كونتينير` | `hickle.lookup.ExpandReferenceContainer` | دالة |
| `هيكل_لوكوب_يكسباند_ريفيرينك_كونتينير_صفّي` | `hickle.lookup.ExpandReferenceContainer.filter` | دالة |
| `هيكل_لوكوب_يكسباند_ريفيرينك_كونتينير_كونفيرت` | `hickle.lookup.ExpandReferenceContainer.convert` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_إنشاء_بيثون_دتيب_داتاسيت` | `hickle.legacy_v3.loaders.load_python3.create_python_dtype_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_إنشاء_سترينجليك_داتاسيت` | `hickle.legacy_v3.loaders.load_python3.create_stringlike_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_إنشاء_لاشيء_داتاسيت` | `hickle.legacy_v3.loaders.load_python3.create_none_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_إنشاء_ليستليك_داتاسيت` | `hickle.legacy_v3.loaders.load_python3.create_listlike_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_جلب_بي_3_نص_نوع` | `hickle.legacy_v3.loaders.load_python3.get_py3_string_type` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_بايتات_داتاسيت` | `hickle.legacy_v3.loaders.load_python3.load_bytes_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_بيثون_دتيب_داتاسيت` | `hickle.legacy_v3.loaders.load_python3.load_python_dtype_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_بيكليد_بيانات` | `hickle.legacy_v3.loaders.load_python3.load_pickled_data` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_صف_داتاسيت` | `hickle.legacy_v3.loaders.load_python3.load_tuple_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_ضبط_داتاسيت` | `hickle.legacy_v3.loaders.load_python3.load_set_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_قائمة_داتاسيت` | `hickle.legacy_v3.loaders.load_python3.load_list_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_لاشيء_داتاسيت` | `hickle.legacy_v3.loaders.load_python3.load_none_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_نص_داتاسيت` | `hickle.legacy_v3.loaders.load_python3.load_string_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_ونيكود_داتاسيت` | `hickle.legacy_v3.loaders.load_python3.load_unicode_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_سيبي_إنشاء_سبارس_داتاسيت` | `hickle.legacy_v3.loaders.load_scipy.create_sparse_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_سيبي_تشيك_هل_سيبي_سبارس_اري` | `hickle.legacy_v3.loaders.load_scipy.check_is_scipy_sparse_array` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_سيبي_حمّل_سبارس_ماتريكس_بيانات` | `hickle.legacy_v3.loaders.load_scipy.load_sparse_matrix_data` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_إنشاء_نب_اري_داتاسيت` | `hickle.legacy_v3.loaders.load_numpy.create_np_array_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_إنشاء_نب_دتيب` | `hickle.legacy_v3.loaders.load_numpy.create_np_dtype` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_إنشاء_نب_سكالار_داتاسيت` | `hickle.legacy_v3.loaders.load_numpy.create_np_scalar_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_تشيك_هل_نومبي_اري` | `hickle.legacy_v3.loaders.load_numpy.check_is_numpy_array` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_حمّل_نب_دتيب_داتاسيت` | `hickle.legacy_v3.loaders.load_numpy.load_np_dtype_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_حمّل_نب_سكالار_داتاسيت` | `hickle.legacy_v3.loaders.load_numpy.load_np_scalar_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_حمّل_نداري_داتاسيت` | `hickle.legacy_v3.loaders.load_numpy.load_ndarray_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_حمّل_نداري_ماسكيد_داتاسيت` | `hickle.legacy_v3.loaders.load_numpy.load_ndarray_masked_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_حمّل_نوثينج` | `hickle.legacy_v3.loaders.load_numpy.load_nothing` | دالة |
| `هيكل_ليجاسي_ف_3_لوكوب_تشيك_هل_نداري_ليك` | `hickle.legacy_v3.lookup.check_is_ndarray_like` | دالة |
| `هيكل_ليجاسي_ف_3_لوكوب_حمّل_نوثينج` | `hickle.legacy_v3.lookup.load_nothing` | دالة |
| `هيكل_ليجاسي_ف_3_لوكوب_ريتورن_أول` | `hickle.legacy_v3.lookup.return_first` | دالة |
| `هيكل_ليجاسي_ف_3_لوكوب_ريجيستير_استثناء_قائمة` | `hickle.legacy_v3.lookup.register_exclude_list` | دالة |
| `هيكل_ليجاسي_ف_3_لوكوب_ريجيستير_كلاس` | `hickle.legacy_v3.lookup.register_class` | دالة |
| `هيكل_ليجاسي_ف_3_لوكوب_ريجيستير_كلاس_استثناء` | `hickle.legacy_v3.lookup.register_class_exclude` | دالة |
| `هيكل_ليجاسي_ف_3_لوكوب_ريجيستير_كلاس_قائمة` | `hickle.legacy_v3.lookup.register_class_list` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_H_5_جمّع_غلاف` | `hickle.legacy_v3.hickle.H5GroupWrapper` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_H_5_جمّع_غلاف_إنشاء_جمّع` | `hickle.legacy_v3.hickle.H5GroupWrapper.create_group` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_H_5_جمّع_غلاف_إنشاء_داتاسيت` | `hickle.legacy_v3.hickle.H5GroupWrapper.create_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_H_5_ملف_غلاف` | `hickle.legacy_v3.hickle.H5FileWrapper` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_H_5_ملف_غلاف_إنشاء_جمّع` | `hickle.legacy_v3.hickle.H5FileWrapper.create_group` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_H_5_ملف_غلاف_إنشاء_داتاسيت` | `hickle.legacy_v3.hickle.H5FileWrapper.create_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_إلى_دو_خطأ` | `hickle.legacy_v3.hickle.ToDoError` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_إنشاء_داتاسيت_لوكوب` | `hickle.legacy_v3.hickle.create_dataset_lookup` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_إنشاء_قاموس_داتاسيت` | `hickle.legacy_v3.hickle.create_dict_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_إنشاء_هكل_جمّع` | `hickle.legacy_v3.hickle.create_hkl_group` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_إنشاء_هكل_داتاسيت` | `hickle.legacy_v3.hickle.create_hkl_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_بي_كونتينير` | `hickle.legacy_v3.hickle.PyContainer` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_بي_كونتينير_كونفيرت` | `hickle.legacy_v3.hickle.PyContainer.convert` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_حمّل` | `hickle.legacy_v3.hickle.load` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_حمّل_داتاسيت` | `hickle.legacy_v3.hickle.load_dataset` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_حمّل_داتاسيت_لوكوب` | `hickle.legacy_v3.hickle.load_dataset_lookup` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_سيرياليزيد_وارنينج` | `hickle.legacy_v3.hickle.SerializedWarning` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_فرّغ` | `hickle.legacy_v3.hickle.dump` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_كلوسيد_ملف_خطأ` | `hickle.legacy_v3.hickle.ClosedFileError` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_ملف_خطأ` | `hickle.legacy_v3.hickle.FileError` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_ملف_وبينير` | `hickle.legacy_v3.hickle.file_opener` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_نو_طابق` | `hickle.legacy_v3.hickle.no_match` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_نو_طابق_حمّل` | `hickle.legacy_v3.hickle.no_match_load` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_نو_طابق_خطأ` | `hickle.legacy_v3.hickle.NoMatchError` | دالة |
| `هيكل_ليجاسي_ف_3_هيلبيرس_تشيك_هل_هاشابل` | `hickle.legacy_v3.helpers.check_is_hashable` | دالة |
| `هيكل_ليجاسي_ف_3_هيلبيرس_تشيك_هل_يتيرابل` | `hickle.legacy_v3.helpers.check_is_iterable` | دالة |
| `هيكل_ليجاسي_ف_3_هيلبيرس_تشيك_يتيرابل_عنصر_نوع` | `hickle.legacy_v3.helpers.check_iterable_item_type` | دالة |
| `هيكل_ليجاسي_ف_3_هيلبيرس_جلب_نوع` | `hickle.legacy_v3.helpers.get_type` | دالة |
| `هيكل_ليجاسي_ف_3_هيلبيرس_جلب_نوع_اند_بيانات` | `hickle.legacy_v3.helpers.get_type_and_data` | دالة |
| `هيكل_ليجاسي_ف_3_هيلبيرس_رتّب_مفاتيح` | `hickle.legacy_v3.helpers.sort_keys` | دالة |
| `هيكل_هيكل_حمّل` | `hickle.hickle.load` | دالة |
| `هيكل_هيكل_حمّل_ونساف` | `hickle.hickle.load_unsafe` | دالة |
| `هيكل_هيكل_روت_كونتينير` | `hickle.hickle.RootContainer` | دالة |
| `هيكل_هيكل_روت_كونتينير_كونفيرت` | `hickle.hickle.RootContainer.convert` | دالة |
| `هيكل_هيكل_فرّغ` | `hickle.hickle.dump` | دالة |
| `هيكل_هيلبيرس_H_5_نود_صفّي_بروكسي` | `hickle.helpers.H5NodeFilterProxy` | دالة |
| `هيكل_هيلبيرس_إلى_دو_خطأ` | `hickle.helpers.ToDoError` | دالة |
| `هيكل_هيلبيرس_بي_كونتينير` | `hickle.helpers.PyContainer` | دالة |
| `هيكل_هيلبيرس_بي_كونتينير_ألحق` | `hickle.helpers.PyContainer.append` | دالة |
| `هيكل_هيلبيرس_بي_كونتينير_صفّي` | `hickle.helpers.PyContainer.filter` | دالة |
| `هيكل_هيلبيرس_بي_كونتينير_كونفيرت` | `hickle.helpers.PyContainer.convert` | دالة |
| `هيكل_هيلبيرس_كونفيرت_نص_اتر` | `hickle.helpers.convert_str_attr` | دالة |
| `هيكل_هيلبيرس_كونفيرت_نص_قائمة_اتر` | `hickle.helpers.convert_str_list_attr` | دالة |
| `هيكل_هيلبيرس_نو_كومبريسيون` | `hickle.helpers.no_compression` | دالة |
| `هيكل_هيلبيرس_نوت_دومبابل` | `hickle.helpers.not_dumpable` | دالة |
| `هيكل_هيلبيرس_نوت_هيكلابل` | `hickle.helpers.NotHicklable` | دالة |
| `هيكل_هيلبيرس_ونساف_ملف_خطأ` | `hickle.helpers.UnsafeFileError` | دالة |
| `هيكل_ليجاسي_ف_3_هيكل_PY2` | `hickle.legacy_v3.hickle.PY2` | ثابت |
| `هيكل_ليجاسي_ف_3_هيكل_PY3` | `hickle.legacy_v3.hickle.PY3` | ثابت |
