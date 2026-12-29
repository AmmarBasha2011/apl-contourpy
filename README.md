Last updated: 2026-12-10

# مكتبة contourpy للغة APL

مكتبة contourpy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `contourpy`.

## التثبيت

```
عمار مكتبة تحميل contourpy
```

أو من داخل مشروعك:

```apl
استورد contourpy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `contourpy`، فلازم تكون متسطبة:

```
pip install contourpy
```

## الكلمات اللي بتضيفها

**92 عنصراً عربياً** (الدوال: 74، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونتاوربي_اري_أدرج_نان_عند_وفسيتس` | `contourpy.array.insert_nan_at_offsets` | دالة |
| `كونتاوربي_اري_احذف_نان` | `contourpy.array.remove_nan` | دالة |
| `كونتاوربي_اري_اوتير_وفسيتس_فروم_قائمة_من_كوديس` | `contourpy.array.outer_offsets_from_list_of_codes` | دالة |
| `كونتاوربي_اري_اوتير_وفسيتس_فروم_قائمة_من_وفسيتس` | `contourpy.array.outer_offsets_from_list_of_offsets` | دالة |
| `كونتاوربي_اري_قسّم_بوينتس_حسب_وفسيتس` | `contourpy.array.split_points_by_offsets` | دالة |
| `كونتاوربي_اري_قسّم_بوينتس_عند_نان` | `contourpy.array.split_points_at_nan` | دالة |
| `كونتاوربي_اري_قسّم_كوديس_حسب_وفسيتس` | `contourpy.array.split_codes_by_offsets` | دالة |
| `كونتاوربي_اري_كوديس_فروم_بوينتس` | `contourpy.array.codes_from_points` | دالة |
| `كونتاوربي_اري_كوديس_فروم_وفسيتس` | `contourpy.array.codes_from_offsets` | دالة |
| `كونتاوربي_اري_كوديس_فروم_وفسيتس_اند_بوينتس` | `contourpy.array.codes_from_offsets_and_points` | دالة |
| `كونتاوربي_اري_كونكات_بوينتس` | `contourpy.array.concat_points` | دالة |
| `كونتاوربي_اري_كونكات_بوينتس_ور_لاشيء` | `contourpy.array.concat_points_or_none` | دالة |
| `كونتاوربي_اري_كونكات_بوينتس_ور_لاشيء_ويث_نان` | `contourpy.array.concat_points_or_none_with_nan` | دالة |
| `كونتاوربي_اري_كونكات_بوينتس_ويث_نان` | `contourpy.array.concat_points_with_nan` | دالة |
| `كونتاوربي_اري_كونكات_كوديس` | `contourpy.array.concat_codes` | دالة |
| `كونتاوربي_اري_كونكات_كوديس_ور_لاشيء` | `contourpy.array.concat_codes_or_none` | دالة |
| `كونتاوربي_اري_كونكات_وفسيتس` | `contourpy.array.concat_offsets` | دالة |
| `كونتاوربي_اري_كونكات_وفسيتس_ور_لاشيء` | `contourpy.array.concat_offsets_or_none` | دالة |
| `كونتاوربي_اري_وفسيتس_فروم_كوديس` | `contourpy.array.offsets_from_codes` | دالة |
| `كونتاوربي_اري_وفسيتس_فروم_لينجثس` | `contourpy.array.offsets_from_lengths` | دالة |
| `كونتاوربي_تيبيتشيك_تشيك_أسطر` | `contourpy.typecheck.check_lines` | دالة |
| `كونتاوربي_تيبيتشيك_تشيك_بوينت_اري` | `contourpy.typecheck.check_point_array` | دالة |
| `كونتاوربي_تيبيتشيك_تشيك_فيليد` | `contourpy.typecheck.check_filled` | دالة |
| `كونتاوربي_تيبيتشيك_تشيك_كود_اري` | `contourpy.typecheck.check_code_array` | دالة |
| `كونتاوربي_تيبيتشيك_تشيك_وفسيت_اري` | `contourpy.typecheck.check_offset_array` | دالة |
| `كونتاوربي_ديتشونك_ديتشونك_أسطر` | `contourpy.dechunk.dechunk_lines` | دالة |
| `كونتاوربي_ديتشونك_ديتشونك_فيليد` | `contourpy.dechunk.dechunk_filled` | دالة |
| `كونتاوربي_ديتشونك_ديتشونك_مولتي_أسطر` | `contourpy.dechunk.dechunk_multi_lines` | دالة |
| `كونتاوربي_ديتشونك_ديتشونك_مولتي_فيليد` | `contourpy.dechunk.dechunk_multi_filled` | دالة |
| `كونتاوربي_كونتاور_جينيراتور` | `contourpy.contour_generator` | دالة |
| `كونتاوربي_كونفيرت_كونفيرت_أسطر` | `contourpy.convert.convert_lines` | دالة |
| `كونتاوربي_كونفيرت_كونفيرت_فيليد` | `contourpy.convert.convert_filled` | دالة |
| `كونتاوربي_كونفيرت_كونفيرت_مولتي_أسطر` | `contourpy.convert.convert_multi_lines` | دالة |
| `كونتاوربي_كونفيرت_كونفيرت_مولتي_فيليد` | `contourpy.convert.convert_multi_filled` | دالة |
| `كونتاوربي_مقطع_تو_فاكتورس` | `contourpy.chunk.two_factors` | دالة |
| `كونتاوربي_مقطع_كالك_مقطع_سيزيس` | `contourpy.chunk.calc_chunk_sizes` | دالة |
| `كونتاوربي_وتيل_بوكيه_وتيل_أسطر_إلى_بوكيه` | `contourpy.util.bokeh_util.lines_to_bokeh` | دالة |
| `كونتاوربي_وتيل_بوكيه_وتيل_فيليد_إلى_بوكيه` | `contourpy.util.bokeh_util.filled_to_bokeh` | دالة |
| `كونتاوربي_وتيل_بيانات_سيمبل` | `contourpy.util.data.simple` | دالة |
| `كونتاوربي_وتيل_بيانات_عشوائي` | `contourpy.util.data.random` | دالة |
| `كونتاوربي_وتيل_رينديرير_رينديرير` | `contourpy.util.renderer.Renderer` | دالة |
| `كونتاوربي_وتيل_رينديرير_رينديرير_أسطر` | `contourpy.util.renderer.Renderer.lines` | دالة |
| `كونتاوربي_وتيل_رينديرير_رينديرير_تيتل` | `contourpy.util.renderer.Renderer.title` | دالة |
| `كونتاوربي_وتيل_رينديرير_رينديرير_جريد` | `contourpy.util.renderer.Renderer.grid` | دالة |
| `كونتاوربي_وتيل_رينديرير_رينديرير_ز_قيم` | `contourpy.util.renderer.Renderer.z_values` | دالة |
| `كونتاوربي_وتيل_رينديرير_رينديرير_ساف` | `contourpy.util.renderer.Renderer.save` | دالة |
| `كونتاوربي_وتيل_رينديرير_رينديرير_ساف_إلى_بوفير` | `contourpy.util.renderer.Renderer.save_to_buffer` | دالة |
| `كونتاوربي_وتيل_رينديرير_رينديرير_شو` | `contourpy.util.renderer.Renderer.show` | دالة |
| `كونتاوربي_وتيل_رينديرير_رينديرير_فيليد` | `contourpy.util.renderer.Renderer.filled` | دالة |
| `كونتاوربي_وتيل_رينديرير_رينديرير_ماسك` | `contourpy.util.renderer.Renderer.mask` | دالة |
| `كونتاوربي_وتيل_رينديرير_رينديرير_مولتي_أسطر` | `contourpy.util.renderer.Renderer.multi_lines` | دالة |
| `كونتاوربي_وتيل_رينديرير_رينديرير_مولتي_فيليد` | `contourpy.util.renderer.Renderer.multi_filled` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_تيست_رينديرير` | `contourpy.util.mpl_renderer.MplTestRenderer` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_ديبوج_رينديرير` | `contourpy.util.mpl_renderer.MplDebugRenderer` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_ديبوج_رينديرير_أسطر` | `contourpy.util.mpl_renderer.MplDebugRenderer.lines` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_ديبوج_رينديرير_بوينت_أرقام` | `contourpy.util.mpl_renderer.MplDebugRenderer.point_numbers` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_ديبوج_رينديرير_ز_ليفيلس` | `contourpy.util.mpl_renderer.MplDebugRenderer.z_levels` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_ديبوج_رينديرير_فيليد` | `contourpy.util.mpl_renderer.MplDebugRenderer.filled` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_ديبوج_رينديرير_كواد_أرقام` | `contourpy.util.mpl_renderer.MplDebugRenderer.quad_numbers` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير` | `contourpy.util.mpl_renderer.MplRenderer` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_أسطر` | `contourpy.util.mpl_renderer.MplRenderer.lines` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_تيتل` | `contourpy.util.mpl_renderer.MplRenderer.title` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_جريد` | `contourpy.util.mpl_renderer.MplRenderer.grid` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_ز_قيم` | `contourpy.util.mpl_renderer.MplRenderer.z_values` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_ساف` | `contourpy.util.mpl_renderer.MplRenderer.save` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_ساف_إلى_بوفير` | `contourpy.util.mpl_renderer.MplRenderer.save_to_buffer` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_شو` | `contourpy.util.mpl_renderer.MplRenderer.show` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_فيليد` | `contourpy.util.mpl_renderer.MplRenderer.filled` | دالة |
| `كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_ماسك` | `contourpy.util.mpl_renderer.MplRenderer.mask` | دالة |
| `كونتاوربي_وتيل_مبل_وتيل_أسطر_إلى_مبل_باثس` | `contourpy.util.mpl_util.lines_to_mpl_paths` | دالة |
| `كونتاوربي_وتيل_مبل_وتيل_فيليد_إلى_مبل_باثس` | `contourpy.util.mpl_util.filled_to_mpl_paths` | دالة |
| `كونتاوربي_ينوم_وتيل_اس_ز_ينتيرب` | `contourpy.enum_util.as_z_interp` | دالة |
| `كونتاوربي_ينوم_وتيل_اس_سطر_نوع` | `contourpy.enum_util.as_line_type` | دالة |
| `كونتاوربي_ينوم_وتيل_اس_فيل_نوع` | `contourpy.enum_util.as_fill_type` | دالة |
| `كونتاوربي_TYPE_تشيكينج` | `contourpy.TYPE_CHECKING` | ثابت |
| `كونتاوربي_أنواع_كلوسيبولي` | `contourpy.types.CLOSEPOLY` | ثابت |
| `كونتاوربي_أنواع_لينيتو` | `contourpy.types.LINETO` | ثابت |
| `كونتاوربي_أنواع_موفيتو` | `contourpy.types.MOVETO` | ثابت |
| `كونتاوربي_اري_TYPE_تشيكينج` | `contourpy.array.TYPE_CHECKING` | ثابت |
| `كونتاوربي_اري_كلوسيبولي` | `contourpy.array.CLOSEPOLY` | ثابت |
| `كونتاوربي_اري_لينيتو` | `contourpy.array.LINETO` | ثابت |
| `كونتاوربي_اري_موفيتو` | `contourpy.array.MOVETO` | ثابت |
| `كونتاوربي_تيبيتشيك_TYPE_تشيكينج` | `contourpy.typecheck.TYPE_CHECKING` | ثابت |
| `كونتاوربي_تيبيتشيك_موفيتو` | `contourpy.typecheck.MOVETO` | ثابت |
| `كونتاوربي_ديتشونك_TYPE_تشيكينج` | `contourpy.dechunk.TYPE_CHECKING` | ثابت |
| `كونتاوربي_كونفيرت_TYPE_تشيكينج` | `contourpy.convert.TYPE_CHECKING` | ثابت |
| `كونتاوربي_كونفيرت_موفيتو` | `contourpy.convert.MOVETO` | ثابت |
| `كونتاوربي_وتيل_بوكيه_وتيل_TYPE_تشيكينج` | `contourpy.util.bokeh_util.TYPE_CHECKING` | ثابت |
| `كونتاوربي_وتيل_بيانات_TYPE_تشيكينج` | `contourpy.util.data.TYPE_CHECKING` | ثابت |
| `كونتاوربي_وتيل_رينديرير_TYPE_تشيكينج` | `contourpy.util.renderer.TYPE_CHECKING` | ثابت |
| `كونتاوربي_وتيل_مبل_رينديرير_TYPE_تشيكينج` | `contourpy.util.mpl_renderer.TYPE_CHECKING` | ثابت |
| `كونتاوربي_وتيل_مبل_وتيل_TYPE_تشيكينج` | `contourpy.util.mpl_util.TYPE_CHECKING` | ثابت |
