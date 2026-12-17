"""مولّد تلقائياً — مكتبة hickle لـ APL.

مكتبة hickle للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hickle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HICKLE_FUNCS = {
    "هيكل_فيليو_كلوسيد_ملف_خطأ": "hickle.fileio.ClosedFileError",
    "هيكل_فيليو_ملف_خطأ": "hickle.fileio.FileError",
    "هيكل_فيليو_ملف_وبينير": "hickle.fileio.file_opener",
    "هيكل_فيليو_نوت_يو_أساس_ليك": "hickle.fileio.not_io_base_like",
    "هيكل_لوديرس_حمّل_بويلتينس_إنشاء_ديكتليك_داتاسيت": "hickle.loaders.load_builtins.create_dictlike_dataset",
    "هيكل_لوديرس_حمّل_بويلتينس_إنشاء_سكالار_داتاسيت": "hickle.loaders.load_builtins.create_scalar_dataset",
    "هيكل_لوديرس_حمّل_بويلتينس_إنشاء_سيتليك_داتاسيت": "hickle.loaders.load_builtins.create_setlike_dataset",
    "هيكل_لوديرس_حمّل_بويلتينس_إنشاء_لاشيء_داتاسيت": "hickle.loaders.load_builtins.create_none_dataset",
    "هيكل_لوديرس_حمّل_بويلتينس_إنشاء_ليستليك_داتاسيت": "hickle.loaders.load_builtins.create_listlike_dataset",
    "هيكل_لوديرس_حمّل_بويلتينس_تشيك_يتيرابل_عنصر_نوع": "hickle.loaders.load_builtins.check_iterable_item_type",
    "هيكل_لوديرس_حمّل_بويلتينس_حمّل_سكالار_داتاسيت": "hickle.loaders.load_builtins.load_scalar_dataset",
    "هيكل_لوديرس_حمّل_بويلتينس_حمّل_قائمة_داتاسيت": "hickle.loaders.load_builtins.load_list_dataset",
    "هيكل_لوديرس_حمّل_بويلتينس_حمّل_لاشيء_داتاسيت": "hickle.loaders.load_builtins.load_none_dataset",
    "هيكل_لوديرس_حمّل_بويلتينس_حمّل_هيكل_4_كس_نص": "hickle.loaders.load_builtins.load_hickle_4_x_string",
    "هيكل_لوديرس_حمّل_بويلتينس_ضبط_ليك_كونتينير": "hickle.loaders.load_builtins.SetLikeContainer",
    "هيكل_لوديرس_حمّل_بويلتينس_ضبط_ليك_كونتينير_ألحق": "hickle.loaders.load_builtins.SetLikeContainer.append",
    "هيكل_لوديرس_حمّل_بويلتينس_ضبط_ليك_كونتينير_كونفيرت": "hickle.loaders.load_builtins.SetLikeContainer.convert",
    "هيكل_لوديرس_حمّل_بويلتينس_قائمة_ليك_كونتينير": "hickle.loaders.load_builtins.ListLikeContainer",
    "هيكل_لوديرس_حمّل_بويلتينس_قائمة_ليك_كونتينير_ألحق": "hickle.loaders.load_builtins.ListLikeContainer.append",
    "هيكل_لوديرس_حمّل_بويلتينس_قائمة_ليك_كونتينير_كونفيرت": "hickle.loaders.load_builtins.ListLikeContainer.convert",
    "هيكل_لوديرس_حمّل_بويلتينس_قاموس_ليك_كونتينير": "hickle.loaders.load_builtins.DictLikeContainer",
    "هيكل_لوديرس_حمّل_بويلتينس_قاموس_ليك_كونتينير_ألحق": "hickle.loaders.load_builtins.DictLikeContainer.append",
    "هيكل_لوديرس_حمّل_بويلتينس_قاموس_ليك_كونتينير_كونفيرت": "hickle.loaders.load_builtins.DictLikeContainer.convert",
    "هيكل_لوديرس_حمّل_سيبي_إنشاء_سبارس_داتاسيت": "hickle.loaders.load_scipy.create_sparse_dataset",
    "هيكل_لوديرس_حمّل_سيبي_ريتورن_أول": "hickle.loaders.load_scipy.return_first",
    "هيكل_لوديرس_حمّل_سيبي_سبارس_ماتريكس_كونتينير": "hickle.loaders.load_scipy.SparseMatrixContainer",
    "هيكل_لوديرس_حمّل_سيبي_سبارس_ماتريكس_كونتينير_ألحق": "hickle.loaders.load_scipy.SparseMatrixContainer.append",
    "هيكل_لوديرس_حمّل_سيبي_سبارس_ماتريكس_كونتينير_كونفيرت": "hickle.loaders.load_scipy.SparseMatrixContainer.convert",
    "هيكل_لوديرس_حمّل_نومبي_ND_اري_ليك_كونتينير": "hickle.loaders.load_numpy.NDArrayLikeContainer",
    "هيكل_لوديرس_حمّل_نومبي_ND_اري_ليك_كونتينير_ألحق": "hickle.loaders.load_numpy.NDArrayLikeContainer.append",
    "هيكل_لوديرس_حمّل_نومبي_ND_اري_ليك_كونتينير_كونفيرت": "hickle.loaders.load_numpy.NDArrayLikeContainer.convert",
    "هيكل_لوديرس_حمّل_نومبي_ND_ماسكيد_اري_كونتينير": "hickle.loaders.load_numpy.NDMaskedArrayContainer",
    "هيكل_لوديرس_حمّل_نومبي_ND_ماسكيد_اري_كونتينير_ألحق": "hickle.loaders.load_numpy.NDMaskedArrayContainer.append",
    "هيكل_لوديرس_حمّل_نومبي_ND_ماسكيد_اري_كونتينير_كونفيرت": "hickle.loaders.load_numpy.NDMaskedArrayContainer.convert",
    "هيكل_لوديرس_حمّل_نومبي_إنشاء_نب_اري_داتاسيت": "hickle.loaders.load_numpy.create_np_array_dataset",
    "هيكل_لوديرس_حمّل_نومبي_إنشاء_نب_دتيب": "hickle.loaders.load_numpy.create_np_dtype",
    "هيكل_لوديرس_حمّل_نومبي_إنشاء_نب_سكالار_داتاسيت": "hickle.loaders.load_numpy.create_np_scalar_dataset",
    "هيكل_لوديرس_حمّل_نومبي_إنشاء_نب_ماسكيد_اري_داتاسيت": "hickle.loaders.load_numpy.create_np_masked_array_dataset",
    "هيكل_لوديرس_حمّل_نومبي_حمّل_نب_دتيب_داتاسيت": "hickle.loaders.load_numpy.load_np_dtype_dataset",
    "هيكل_لوديرس_حمّل_نومبي_حمّل_نب_سكالار_داتاسيت": "hickle.loaders.load_numpy.load_np_scalar_dataset",
    "هيكل_لوديرس_حمّل_نومبي_حمّل_نداري_داتاسيت": "hickle.loaders.load_numpy.load_ndarray_dataset",
    "هيكل_لوديرس_حمّل_نومبي_حمّل_نداري_ماسكيد_داتاسيت": "hickle.loaders.load_numpy.load_ndarray_masked_dataset",
    "هيكل_لوكوب_أساس_ماناجير": "hickle.lookup.BaseManager",
    "هيكل_لوكوب_أساس_ماناجير_إنشاء_ماناجير": "hickle.lookup.BaseManager.create_manager",
    "هيكل_لوكوب_أساس_ماناجير_جلب_ماناجير": "hickle.lookup.BaseManager.get_manager",
    "هيكل_لوكوب_إنشاء_بيكليد_داتاسيت": "hickle.lookup.create_pickled_dataset",
    "هيكل_لوكوب_باكاج_يمبورت_دروبيد": "hickle.lookup.PackageImportDropped",
    "هيكل_لوكوب_بيانات_ريكوفيريد_وارنينج": "hickle.lookup.DataRecoveredWarning",
    "هيكل_لوكوب_حمّل_بيكليد_بيانات": "hickle.lookup.load_pickled_data",
    "هيكل_لوكوب_حمّل_نوثينج": "hickle.lookup.load_nothing",
    "هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير": "hickle.lookup.RestrictedTypeUnpickler",
    "هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير_جد_كلاس": "hickle.lookup.RestrictedTypeUnpickler.find_class",
    "هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير_حمّل_بويلد": "hickle.lookup.RestrictedTypeUnpickler.load_build",
    "هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير_حمّل_ريدوك": "hickle.lookup.RestrictedTypeUnpickler.load_reduce",
    "هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير_حمّل_نيوبج": "hickle.lookup.RestrictedTypeUnpickler.load_newobj",
    "هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير_حمّل_نيوبج_يكس": "hickle.lookup.RestrictedTypeUnpickler.load_newobj_ex",
    "هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير_حمّل_وبج": "hickle.lookup.RestrictedTypeUnpickler.load_obj",
    "هيكل_لوكوب_ريستريكتيد_نوع_ونبيكلير_حمّل_ينست": "hickle.lookup.RestrictedTypeUnpickler.load_inst",
    "هيكل_لوكوب_ريفيرينك_خطأ": "hickle.lookup.ReferenceError",
    "هيكل_لوكوب_ريفيرينك_ماناجير": "hickle.lookup.ReferenceManager",
    "هيكل_لوكوب_ريفيرينك_ماناجير_إنشاء_ماناجير": "hickle.lookup.ReferenceManager.create_manager",
    "هيكل_لوكوب_ريفيرينك_ماناجير_جلب_روت": "hickle.lookup.ReferenceManager.get_root",
    "هيكل_لوكوب_ريفيرينك_ماناجير_ريسولف_نوع": "hickle.lookup.ReferenceManager.resolve_type",
    "هيكل_لوكوب_ريفيرينك_ماناجير_ستور_نوع": "hickle.lookup.ReferenceManager.store_type",
    "هيكل_لوكوب_ريكوفير_جمّع_كونتينير": "hickle.lookup.RecoverGroupContainer",
    "هيكل_لوكوب_ريكوفير_جمّع_كونتينير_ألحق": "hickle.lookup.RecoverGroupContainer.append",
    "هيكل_لوكوب_ريكوفير_جمّع_كونتينير_صفّي": "hickle.lookup.RecoverGroupContainer.filter",
    "هيكل_لوكوب_ريكوفير_جمّع_كونتينير_كونفيرت": "hickle.lookup.RecoverGroupContainer.convert",
    "هيكل_لوكوب_ريكوفير_كوستوم_داتاسيت": "hickle.lookup.recover_custom_dataset",
    "هيكل_لوكوب_ريكوفيريد_جمّع": "hickle.lookup.RecoveredGroup",
    "هيكل_لوكوب_ريكوفيريد_داتاسيت": "hickle.lookup.RecoveredDataset",
    "هيكل_لوكوب_ساف_حمّل_نوع": "hickle.lookup.safe_load_type",
    "هيكل_لوكوب_ساف_فيكس_لامبدا_وبج_نوع": "hickle.lookup.safe_fix_lambda_obj_type",
    "هيكل_لوكوب_سيرياليزيد_وارنينج": "hickle.lookup.SerializedWarning",
    "هيكل_لوكوب_فرّغ_نوثينج": "hickle.lookup.dump_nothing",
    "هيكل_لوكوب_فيكس_لامبدا_وبج_نوع": "hickle.lookup.fix_lambda_obj_type",
    "هيكل_لوكوب_لودير_ماناجير": "hickle.lookup.LoaderManager",
    "هيكل_لوكوب_لودير_ماناجير_إنشاء_ماناجير": "hickle.lookup.LoaderManager.create_manager",
    "هيكل_لوكوب_لودير_ماناجير_حمّل_لودير": "hickle.lookup.LoaderManager.load_loader",
    "هيكل_لوكوب_لودير_ماناجير_ريجيستير_كلاس": "hickle.lookup.LoaderManager.register_class",
    "هيكل_لوكوب_لودير_ماناجير_ريجيستير_كلاس_استثناء": "hickle.lookup.LoaderManager.register_class_exclude",
    "هيكل_لوكوب_لوكوب_خطأ": "hickle.lookup.LookupError",
    "هيكل_لوكوب_ماناجير_ميتا": "hickle.lookup.ManagerMeta",
    "هيكل_لوكوب_محاولة_ريكوفير_كوستوم": "hickle.lookup.AttemptRecoverCustom",
    "هيكل_لوكوب_موكيد_لامبدا_وارنينج": "hickle.lookup.MockedLambdaWarning",
    "هيكل_لوكوب_نو_كونتينير": "hickle.lookup.NoContainer",
    "هيكل_لوكوب_نو_كونتينير_كونفيرت": "hickle.lookup.NoContainer.convert",
    "هيكل_لوكوب_نود_ريفيرينك": "hickle.lookup.NodeReference",
    "هيكل_لوكوب_نوع_ليجاسي_مرو": "hickle.lookup.type_legacy_mro",
    "هيكل_لوكوب_يكسباند_ريفيرينك_كونتينير": "hickle.lookup.ExpandReferenceContainer",
    "هيكل_لوكوب_يكسباند_ريفيرينك_كونتينير_صفّي": "hickle.lookup.ExpandReferenceContainer.filter",
    "هيكل_لوكوب_يكسباند_ريفيرينك_كونتينير_كونفيرت": "hickle.lookup.ExpandReferenceContainer.convert",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_إنشاء_بيثون_دتيب_داتاسيت": "hickle.legacy_v3.loaders.load_python3.create_python_dtype_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_إنشاء_سترينجليك_داتاسيت": "hickle.legacy_v3.loaders.load_python3.create_stringlike_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_إنشاء_لاشيء_داتاسيت": "hickle.legacy_v3.loaders.load_python3.create_none_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_إنشاء_ليستليك_داتاسيت": "hickle.legacy_v3.loaders.load_python3.create_listlike_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_جلب_بي_3_نص_نوع": "hickle.legacy_v3.loaders.load_python3.get_py3_string_type",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_بايتات_داتاسيت": "hickle.legacy_v3.loaders.load_python3.load_bytes_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_بيثون_دتيب_داتاسيت": "hickle.legacy_v3.loaders.load_python3.load_python_dtype_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_بيكليد_بيانات": "hickle.legacy_v3.loaders.load_python3.load_pickled_data",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_صف_داتاسيت": "hickle.legacy_v3.loaders.load_python3.load_tuple_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_ضبط_داتاسيت": "hickle.legacy_v3.loaders.load_python3.load_set_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_قائمة_داتاسيت": "hickle.legacy_v3.loaders.load_python3.load_list_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_لاشيء_داتاسيت": "hickle.legacy_v3.loaders.load_python3.load_none_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_نص_داتاسيت": "hickle.legacy_v3.loaders.load_python3.load_string_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_بيثون_3_حمّل_ونيكود_داتاسيت": "hickle.legacy_v3.loaders.load_python3.load_unicode_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_سيبي_إنشاء_سبارس_داتاسيت": "hickle.legacy_v3.loaders.load_scipy.create_sparse_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_سيبي_تشيك_هل_سيبي_سبارس_اري": "hickle.legacy_v3.loaders.load_scipy.check_is_scipy_sparse_array",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_سيبي_حمّل_سبارس_ماتريكس_بيانات": "hickle.legacy_v3.loaders.load_scipy.load_sparse_matrix_data",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_إنشاء_نب_اري_داتاسيت": "hickle.legacy_v3.loaders.load_numpy.create_np_array_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_إنشاء_نب_دتيب": "hickle.legacy_v3.loaders.load_numpy.create_np_dtype",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_إنشاء_نب_سكالار_داتاسيت": "hickle.legacy_v3.loaders.load_numpy.create_np_scalar_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_تشيك_هل_نومبي_اري": "hickle.legacy_v3.loaders.load_numpy.check_is_numpy_array",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_حمّل_نب_دتيب_داتاسيت": "hickle.legacy_v3.loaders.load_numpy.load_np_dtype_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_حمّل_نب_سكالار_داتاسيت": "hickle.legacy_v3.loaders.load_numpy.load_np_scalar_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_حمّل_نداري_داتاسيت": "hickle.legacy_v3.loaders.load_numpy.load_ndarray_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_حمّل_نداري_ماسكيد_داتاسيت": "hickle.legacy_v3.loaders.load_numpy.load_ndarray_masked_dataset",
    "هيكل_ليجاسي_ف_3_لوديرس_حمّل_نومبي_حمّل_نوثينج": "hickle.legacy_v3.loaders.load_numpy.load_nothing",
    "هيكل_ليجاسي_ف_3_لوكوب_تشيك_هل_نداري_ليك": "hickle.legacy_v3.lookup.check_is_ndarray_like",
    "هيكل_ليجاسي_ف_3_لوكوب_حمّل_نوثينج": "hickle.legacy_v3.lookup.load_nothing",
    "هيكل_ليجاسي_ف_3_لوكوب_ريتورن_أول": "hickle.legacy_v3.lookup.return_first",
    "هيكل_ليجاسي_ف_3_لوكوب_ريجيستير_استثناء_قائمة": "hickle.legacy_v3.lookup.register_exclude_list",
    "هيكل_ليجاسي_ف_3_لوكوب_ريجيستير_كلاس": "hickle.legacy_v3.lookup.register_class",
    "هيكل_ليجاسي_ف_3_لوكوب_ريجيستير_كلاس_استثناء": "hickle.legacy_v3.lookup.register_class_exclude",
    "هيكل_ليجاسي_ف_3_لوكوب_ريجيستير_كلاس_قائمة": "hickle.legacy_v3.lookup.register_class_list",
    "هيكل_ليجاسي_ف_3_هيكل_H_5_جمّع_غلاف": "hickle.legacy_v3.hickle.H5GroupWrapper",
    "هيكل_ليجاسي_ف_3_هيكل_H_5_جمّع_غلاف_إنشاء_جمّع": "hickle.legacy_v3.hickle.H5GroupWrapper.create_group",
    "هيكل_ليجاسي_ف_3_هيكل_H_5_جمّع_غلاف_إنشاء_داتاسيت": "hickle.legacy_v3.hickle.H5GroupWrapper.create_dataset",
    "هيكل_ليجاسي_ف_3_هيكل_H_5_ملف_غلاف": "hickle.legacy_v3.hickle.H5FileWrapper",
    "هيكل_ليجاسي_ف_3_هيكل_H_5_ملف_غلاف_إنشاء_جمّع": "hickle.legacy_v3.hickle.H5FileWrapper.create_group",
    "هيكل_ليجاسي_ف_3_هيكل_H_5_ملف_غلاف_إنشاء_داتاسيت": "hickle.legacy_v3.hickle.H5FileWrapper.create_dataset",
    "هيكل_ليجاسي_ف_3_هيكل_إلى_دو_خطأ": "hickle.legacy_v3.hickle.ToDoError",
    "هيكل_ليجاسي_ف_3_هيكل_إنشاء_داتاسيت_لوكوب": "hickle.legacy_v3.hickle.create_dataset_lookup",
    "هيكل_ليجاسي_ف_3_هيكل_إنشاء_قاموس_داتاسيت": "hickle.legacy_v3.hickle.create_dict_dataset",
    "هيكل_ليجاسي_ف_3_هيكل_إنشاء_هكل_جمّع": "hickle.legacy_v3.hickle.create_hkl_group",
    "هيكل_ليجاسي_ف_3_هيكل_إنشاء_هكل_داتاسيت": "hickle.legacy_v3.hickle.create_hkl_dataset",
    "هيكل_ليجاسي_ف_3_هيكل_بي_كونتينير": "hickle.legacy_v3.hickle.PyContainer",
    "هيكل_ليجاسي_ف_3_هيكل_بي_كونتينير_كونفيرت": "hickle.legacy_v3.hickle.PyContainer.convert",
    "هيكل_ليجاسي_ف_3_هيكل_حمّل": "hickle.legacy_v3.hickle.load",
    "هيكل_ليجاسي_ف_3_هيكل_حمّل_داتاسيت": "hickle.legacy_v3.hickle.load_dataset",
    "هيكل_ليجاسي_ف_3_هيكل_حمّل_داتاسيت_لوكوب": "hickle.legacy_v3.hickle.load_dataset_lookup",
    "هيكل_ليجاسي_ف_3_هيكل_سيرياليزيد_وارنينج": "hickle.legacy_v3.hickle.SerializedWarning",
    "هيكل_ليجاسي_ف_3_هيكل_فرّغ": "hickle.legacy_v3.hickle.dump",
    "هيكل_ليجاسي_ف_3_هيكل_كلوسيد_ملف_خطأ": "hickle.legacy_v3.hickle.ClosedFileError",
    "هيكل_ليجاسي_ف_3_هيكل_ملف_خطأ": "hickle.legacy_v3.hickle.FileError",
    "هيكل_ليجاسي_ف_3_هيكل_ملف_وبينير": "hickle.legacy_v3.hickle.file_opener",
    "هيكل_ليجاسي_ف_3_هيكل_نو_طابق": "hickle.legacy_v3.hickle.no_match",
    "هيكل_ليجاسي_ف_3_هيكل_نو_طابق_حمّل": "hickle.legacy_v3.hickle.no_match_load",
    "هيكل_ليجاسي_ف_3_هيكل_نو_طابق_خطأ": "hickle.legacy_v3.hickle.NoMatchError",
    "هيكل_ليجاسي_ف_3_هيلبيرس_تشيك_هل_هاشابل": "hickle.legacy_v3.helpers.check_is_hashable",
    "هيكل_ليجاسي_ف_3_هيلبيرس_تشيك_هل_يتيرابل": "hickle.legacy_v3.helpers.check_is_iterable",
    "هيكل_ليجاسي_ف_3_هيلبيرس_تشيك_يتيرابل_عنصر_نوع": "hickle.legacy_v3.helpers.check_iterable_item_type",
    "هيكل_ليجاسي_ف_3_هيلبيرس_جلب_نوع": "hickle.legacy_v3.helpers.get_type",
    "هيكل_ليجاسي_ف_3_هيلبيرس_جلب_نوع_اند_بيانات": "hickle.legacy_v3.helpers.get_type_and_data",
    "هيكل_ليجاسي_ف_3_هيلبيرس_رتّب_مفاتيح": "hickle.legacy_v3.helpers.sort_keys",
    "هيكل_هيكل_حمّل": "hickle.hickle.load",
    "هيكل_هيكل_حمّل_ونساف": "hickle.hickle.load_unsafe",
    "هيكل_هيكل_روت_كونتينير": "hickle.hickle.RootContainer",
    "هيكل_هيكل_روت_كونتينير_كونفيرت": "hickle.hickle.RootContainer.convert",
    "هيكل_هيكل_فرّغ": "hickle.hickle.dump",
    "هيكل_هيلبيرس_H_5_نود_صفّي_بروكسي": "hickle.helpers.H5NodeFilterProxy",
    "هيكل_هيلبيرس_إلى_دو_خطأ": "hickle.helpers.ToDoError",
    "هيكل_هيلبيرس_بي_كونتينير": "hickle.helpers.PyContainer",
    "هيكل_هيلبيرس_بي_كونتينير_ألحق": "hickle.helpers.PyContainer.append",
    "هيكل_هيلبيرس_بي_كونتينير_صفّي": "hickle.helpers.PyContainer.filter",
    "هيكل_هيلبيرس_بي_كونتينير_كونفيرت": "hickle.helpers.PyContainer.convert",
    "هيكل_هيلبيرس_كونفيرت_نص_اتر": "hickle.helpers.convert_str_attr",
    "هيكل_هيلبيرس_كونفيرت_نص_قائمة_اتر": "hickle.helpers.convert_str_list_attr",
    "هيكل_هيلبيرس_نو_كومبريسيون": "hickle.helpers.no_compression",
    "هيكل_هيلبيرس_نوت_دومبابل": "hickle.helpers.not_dumpable",
    "هيكل_هيلبيرس_نوت_هيكلابل": "hickle.helpers.NotHicklable",
    "هيكل_هيلبيرس_ونساف_ملف_خطأ": "hickle.helpers.UnsafeFileError",
}

HICKLE_CONSTS = {
    "هيكل_ليجاسي_ف_3_هيكل_PY2": "hickle.legacy_v3.hickle.PY2",
    "هيكل_ليجاسي_ف_3_هيكل_PY3": "hickle.legacy_v3.hickle.PY3",
}

IMPORT_MODULES = ['hickle', 'hickle.fileio', 'hickle.helpers', 'hickle.hickle', 'hickle.legacy_v3.helpers', 'hickle.legacy_v3.hickle', 'hickle.legacy_v3.loaders.load_numpy', 'hickle.legacy_v3.loaders.load_python3', 'hickle.legacy_v3.loaders.load_scipy', 'hickle.legacy_v3.lookup', 'hickle.loaders.load_builtins', 'hickle.loaders.load_numpy', 'hickle.loaders.load_scipy', 'hickle.lookup']
IMPORT_CHECK = r"(?<![\w.])(?:hickle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HICKLE_HELP = [
    "# hickle - مكتبة hickle للغة APL",
]

_HICKLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hickle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HICKLE_CONSTS:
        return HICKLE_CONSTS[word]
    if word in HICKLE_FUNCS:
        return HICKLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HICKLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HICKLE_TOKEN.sub(_hickle_replace, text)
