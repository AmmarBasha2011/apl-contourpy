"""مولّد تلقائياً — مكتبة contourpy لـ APL.

مكتبة contourpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية contourpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONTOURPY_FUNCS = {
    "كونتاوربي_اري_أدرج_نان_عند_وفسيتس": "contourpy.array.insert_nan_at_offsets",
    "كونتاوربي_اري_احذف_نان": "contourpy.array.remove_nan",
    "كونتاوربي_اري_اوتير_وفسيتس_فروم_قائمة_من_كوديس": "contourpy.array.outer_offsets_from_list_of_codes",
    "كونتاوربي_اري_اوتير_وفسيتس_فروم_قائمة_من_وفسيتس": "contourpy.array.outer_offsets_from_list_of_offsets",
    "كونتاوربي_اري_قسّم_بوينتس_حسب_وفسيتس": "contourpy.array.split_points_by_offsets",
    "كونتاوربي_اري_قسّم_بوينتس_عند_نان": "contourpy.array.split_points_at_nan",
    "كونتاوربي_اري_قسّم_كوديس_حسب_وفسيتس": "contourpy.array.split_codes_by_offsets",
    "كونتاوربي_اري_كوديس_فروم_بوينتس": "contourpy.array.codes_from_points",
    "كونتاوربي_اري_كوديس_فروم_وفسيتس": "contourpy.array.codes_from_offsets",
    "كونتاوربي_اري_كوديس_فروم_وفسيتس_اند_بوينتس": "contourpy.array.codes_from_offsets_and_points",
    "كونتاوربي_اري_كونكات_بوينتس": "contourpy.array.concat_points",
    "كونتاوربي_اري_كونكات_بوينتس_ور_لاشيء": "contourpy.array.concat_points_or_none",
    "كونتاوربي_اري_كونكات_بوينتس_ور_لاشيء_ويث_نان": "contourpy.array.concat_points_or_none_with_nan",
    "كونتاوربي_اري_كونكات_بوينتس_ويث_نان": "contourpy.array.concat_points_with_nan",
    "كونتاوربي_اري_كونكات_كوديس": "contourpy.array.concat_codes",
    "كونتاوربي_اري_كونكات_كوديس_ور_لاشيء": "contourpy.array.concat_codes_or_none",
    "كونتاوربي_اري_كونكات_وفسيتس": "contourpy.array.concat_offsets",
    "كونتاوربي_اري_كونكات_وفسيتس_ور_لاشيء": "contourpy.array.concat_offsets_or_none",
    "كونتاوربي_اري_وفسيتس_فروم_كوديس": "contourpy.array.offsets_from_codes",
    "كونتاوربي_اري_وفسيتس_فروم_لينجثس": "contourpy.array.offsets_from_lengths",
    "كونتاوربي_تيبيتشيك_تشيك_أسطر": "contourpy.typecheck.check_lines",
    "كونتاوربي_تيبيتشيك_تشيك_بوينت_اري": "contourpy.typecheck.check_point_array",
    "كونتاوربي_تيبيتشيك_تشيك_فيليد": "contourpy.typecheck.check_filled",
    "كونتاوربي_تيبيتشيك_تشيك_كود_اري": "contourpy.typecheck.check_code_array",
    "كونتاوربي_تيبيتشيك_تشيك_وفسيت_اري": "contourpy.typecheck.check_offset_array",
    "كونتاوربي_ديتشونك_ديتشونك_أسطر": "contourpy.dechunk.dechunk_lines",
    "كونتاوربي_ديتشونك_ديتشونك_فيليد": "contourpy.dechunk.dechunk_filled",
    "كونتاوربي_ديتشونك_ديتشونك_مولتي_أسطر": "contourpy.dechunk.dechunk_multi_lines",
    "كونتاوربي_ديتشونك_ديتشونك_مولتي_فيليد": "contourpy.dechunk.dechunk_multi_filled",
    "كونتاوربي_كونتاور_جينيراتور": "contourpy.contour_generator",
    "كونتاوربي_كونفيرت_كونفيرت_أسطر": "contourpy.convert.convert_lines",
    "كونتاوربي_كونفيرت_كونفيرت_فيليد": "contourpy.convert.convert_filled",
    "كونتاوربي_كونفيرت_كونفيرت_مولتي_أسطر": "contourpy.convert.convert_multi_lines",
    "كونتاوربي_كونفيرت_كونفيرت_مولتي_فيليد": "contourpy.convert.convert_multi_filled",
    "كونتاوربي_مقطع_تو_فاكتورس": "contourpy.chunk.two_factors",
    "كونتاوربي_مقطع_كالك_مقطع_سيزيس": "contourpy.chunk.calc_chunk_sizes",
    "كونتاوربي_وتيل_بوكيه_وتيل_أسطر_إلى_بوكيه": "contourpy.util.bokeh_util.lines_to_bokeh",
    "كونتاوربي_وتيل_بوكيه_وتيل_فيليد_إلى_بوكيه": "contourpy.util.bokeh_util.filled_to_bokeh",
    "كونتاوربي_وتيل_بيانات_سيمبل": "contourpy.util.data.simple",
    "كونتاوربي_وتيل_بيانات_عشوائي": "contourpy.util.data.random",
    "كونتاوربي_وتيل_رينديرير_رينديرير": "contourpy.util.renderer.Renderer",
    "كونتاوربي_وتيل_رينديرير_رينديرير_أسطر": "contourpy.util.renderer.Renderer.lines",
    "كونتاوربي_وتيل_رينديرير_رينديرير_تيتل": "contourpy.util.renderer.Renderer.title",
    "كونتاوربي_وتيل_رينديرير_رينديرير_جريد": "contourpy.util.renderer.Renderer.grid",
    "كونتاوربي_وتيل_رينديرير_رينديرير_ز_قيم": "contourpy.util.renderer.Renderer.z_values",
    "كونتاوربي_وتيل_رينديرير_رينديرير_ساف": "contourpy.util.renderer.Renderer.save",
    "كونتاوربي_وتيل_رينديرير_رينديرير_ساف_إلى_بوفير": "contourpy.util.renderer.Renderer.save_to_buffer",
    "كونتاوربي_وتيل_رينديرير_رينديرير_شو": "contourpy.util.renderer.Renderer.show",
    "كونتاوربي_وتيل_رينديرير_رينديرير_فيليد": "contourpy.util.renderer.Renderer.filled",
    "كونتاوربي_وتيل_رينديرير_رينديرير_ماسك": "contourpy.util.renderer.Renderer.mask",
    "كونتاوربي_وتيل_رينديرير_رينديرير_مولتي_أسطر": "contourpy.util.renderer.Renderer.multi_lines",
    "كونتاوربي_وتيل_رينديرير_رينديرير_مولتي_فيليد": "contourpy.util.renderer.Renderer.multi_filled",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_تيست_رينديرير": "contourpy.util.mpl_renderer.MplTestRenderer",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_ديبوج_رينديرير": "contourpy.util.mpl_renderer.MplDebugRenderer",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_ديبوج_رينديرير_أسطر": "contourpy.util.mpl_renderer.MplDebugRenderer.lines",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_ديبوج_رينديرير_بوينت_أرقام": "contourpy.util.mpl_renderer.MplDebugRenderer.point_numbers",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_ديبوج_رينديرير_ز_ليفيلس": "contourpy.util.mpl_renderer.MplDebugRenderer.z_levels",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_ديبوج_رينديرير_فيليد": "contourpy.util.mpl_renderer.MplDebugRenderer.filled",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_ديبوج_رينديرير_كواد_أرقام": "contourpy.util.mpl_renderer.MplDebugRenderer.quad_numbers",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير": "contourpy.util.mpl_renderer.MplRenderer",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_أسطر": "contourpy.util.mpl_renderer.MplRenderer.lines",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_تيتل": "contourpy.util.mpl_renderer.MplRenderer.title",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_جريد": "contourpy.util.mpl_renderer.MplRenderer.grid",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_ز_قيم": "contourpy.util.mpl_renderer.MplRenderer.z_values",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_ساف": "contourpy.util.mpl_renderer.MplRenderer.save",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_ساف_إلى_بوفير": "contourpy.util.mpl_renderer.MplRenderer.save_to_buffer",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_شو": "contourpy.util.mpl_renderer.MplRenderer.show",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_فيليد": "contourpy.util.mpl_renderer.MplRenderer.filled",
    "كونتاوربي_وتيل_مبل_رينديرير_مبل_رينديرير_ماسك": "contourpy.util.mpl_renderer.MplRenderer.mask",
    "كونتاوربي_وتيل_مبل_وتيل_أسطر_إلى_مبل_باثس": "contourpy.util.mpl_util.lines_to_mpl_paths",
    "كونتاوربي_وتيل_مبل_وتيل_فيليد_إلى_مبل_باثس": "contourpy.util.mpl_util.filled_to_mpl_paths",
    "كونتاوربي_ينوم_وتيل_اس_ز_ينتيرب": "contourpy.enum_util.as_z_interp",
    "كونتاوربي_ينوم_وتيل_اس_سطر_نوع": "contourpy.enum_util.as_line_type",
    "كونتاوربي_ينوم_وتيل_اس_فيل_نوع": "contourpy.enum_util.as_fill_type",
}

CONTOURPY_CONSTS = {
    "كونتاوربي_TYPE_تشيكينج": "contourpy.TYPE_CHECKING",
    "كونتاوربي_أنواع_كلوسيبولي": "contourpy.types.CLOSEPOLY",
    "كونتاوربي_أنواع_لينيتو": "contourpy.types.LINETO",
    "كونتاوربي_أنواع_موفيتو": "contourpy.types.MOVETO",
    "كونتاوربي_اري_TYPE_تشيكينج": "contourpy.array.TYPE_CHECKING",
    "كونتاوربي_اري_كلوسيبولي": "contourpy.array.CLOSEPOLY",
    "كونتاوربي_اري_لينيتو": "contourpy.array.LINETO",
    "كونتاوربي_اري_موفيتو": "contourpy.array.MOVETO",
    "كونتاوربي_تيبيتشيك_TYPE_تشيكينج": "contourpy.typecheck.TYPE_CHECKING",
    "كونتاوربي_تيبيتشيك_موفيتو": "contourpy.typecheck.MOVETO",
    "كونتاوربي_ديتشونك_TYPE_تشيكينج": "contourpy.dechunk.TYPE_CHECKING",
    "كونتاوربي_كونفيرت_TYPE_تشيكينج": "contourpy.convert.TYPE_CHECKING",
    "كونتاوربي_كونفيرت_موفيتو": "contourpy.convert.MOVETO",
    "كونتاوربي_وتيل_بوكيه_وتيل_TYPE_تشيكينج": "contourpy.util.bokeh_util.TYPE_CHECKING",
    "كونتاوربي_وتيل_بيانات_TYPE_تشيكينج": "contourpy.util.data.TYPE_CHECKING",
    "كونتاوربي_وتيل_رينديرير_TYPE_تشيكينج": "contourpy.util.renderer.TYPE_CHECKING",
    "كونتاوربي_وتيل_مبل_رينديرير_TYPE_تشيكينج": "contourpy.util.mpl_renderer.TYPE_CHECKING",
    "كونتاوربي_وتيل_مبل_وتيل_TYPE_تشيكينج": "contourpy.util.mpl_util.TYPE_CHECKING",
}

IMPORT_MODULES = ['contourpy', 'contourpy.array', 'contourpy.chunk', 'contourpy.convert', 'contourpy.dechunk', 'contourpy.enum_util', 'contourpy.typecheck', 'contourpy.types', 'contourpy.util.bokeh_util', 'contourpy.util.data', 'contourpy.util.mpl_renderer', 'contourpy.util.mpl_util', 'contourpy.util.renderer']
IMPORT_CHECK = r"(?<![\w.])(?:contourpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONTOURPY_HELP = [
    "# contourpy - مكتبة contourpy للغة APL",
]

_CONTOURPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _contourpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONTOURPY_CONSTS:
        return CONTOURPY_CONSTS[word]
    if word in CONTOURPY_FUNCS:
        return CONTOURPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONTOURPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONTOURPY_TOKEN.sub(_contourpy_replace, text)
