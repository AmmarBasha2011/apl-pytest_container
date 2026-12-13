"""مولّد تلقائياً — مكتبة pytest_container لـ APL.

مكتبة pytest_container للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_container، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_CONTAINER_FUNCS = {
    "بيتيست_كونتينير_بود_بود": "pytest_container.pod.Pod",
    "بيتيست_كونتينير_بود_بود_بيانات": "pytest_container.pod.PodData",
    "بيتيست_كونتينير_بود_بود_فروم_بيتيست_بارام": "pytest_container.pod.pod_from_pytest_param",
    "بيتيست_كونتينير_بود_بود_لاونتشير": "pytest_container.pod.PodLauncher",
    "بيتيست_كونتينير_بود_بود_لاونتشير_فروم_بيتيستكونفيج": "pytest_container.pod.PodLauncher.from_pytestconfig",
    "بيتيست_كونتينير_بود_بود_لاونتشير_لاونتش_بود": "pytest_container.pod.PodLauncher.launch_pod",
    "بيتيست_كونتينير_بود_ينفرا_كونتينير_يد_فروم_بود_ينسبيكت": "pytest_container.pod.infra_container_id_from_pod_inspect",
    "بيتيست_كونتينير_بويلد_جيت_ريبوسيتوري_بويلد": "pytest_container.build.GitRepositoryBuild",
    "بيتيست_كونتينير_بويلد_مولتي_ستاج_بويلد": "pytest_container.build.MultiStageBuild",
    "بيتيست_كونتينير_بويلد_مولتي_ستاج_بويلد_بريبار_بويلد": "pytest_container.build.MultiStageBuild.prepare_build",
    "بيتيست_كونتينير_بويلد_مولتي_ستاج_بويلد_بويلد": "pytest_container.build.MultiStageBuild.build",
    "بيتيست_كونتينير_بويلد_مولتي_ستاج_بويلد_شغّل_بويلد_ستيب": "pytest_container.build.MultiStageBuild.run_build_step",
    "بيتيست_كونتينير_تسجيل_ضبط_ينتيرنال_تسجيل_ليفيل": "pytest_container.logging.set_internal_logging_level",
    "بيتيست_كونتينير_رونتيم_إلى_بارام_ميكسين": "pytest_container.runtime.ToParamMixin",
    "بيتيست_كونتينير_رونتيم_إلى_بارام_ميكسين_إلى_بيتيست_بارام": "pytest_container.runtime.ToParamMixin.to_pytest_param",
    "بيتيست_كونتينير_رونتيم_بودمان_رونتيم": "pytest_container.runtime.PodmanRuntime",
    "بيتيست_كونتينير_رونتيم_بودمان_رونتيم_سوبورتس_هيلثتشيك_ينهيريت_فروم_أساس": "pytest_container.runtime.PodmanRuntime.supports_healthcheck_inherit_from_base",
    "بيتيست_كونتينير_رونتيم_بودمان_رونتيم_فيرسيون": "pytest_container.runtime.PodmanRuntime.version",
    "بيتيست_كونتينير_رونتيم_بودمان_رونتيم_ينسبيكت_كونتينير": "pytest_container.runtime.PodmanRuntime.inspect_container",
    "بيتيست_كونتينير_رونتيم_جلب_سيليكتيد_رونتيم": "pytest_container.runtime.get_selected_runtime",
    "بيتيست_كونتينير_رونتيم_دوكير_رونتيم": "pytest_container.runtime.DockerRuntime",
    "بيتيست_كونتينير_رونتيم_دوكير_رونتيم_فيرسيون": "pytest_container.runtime.DockerRuntime.version",
    "بيتيست_كونتينير_رونتيم_دوكير_رونتيم_ينسبيكت_كونتينير": "pytest_container.runtime.DockerRuntime.inspect_container",
    "بيتيست_كونتينير_رونتيم_فيرسيون": "pytest_container.runtime.Version",
    "بيتيست_كونتينير_رونتيم_فيرسيون_بارس": "pytest_container.runtime.Version.parse",
    "بيتيست_كونتينير_رونتيم_وسي_رونتيم_ABC": "pytest_container.runtime.OciRuntimeABC",
    "بيتيست_كونتينير_رونتيم_وسي_رونتيم_ABC_جلب_كونتينير_هيلث": "pytest_container.runtime.OciRuntimeABC.get_container_health",
    "بيتيست_كونتينير_رونتيم_وسي_رونتيم_ABC_ينسبيكت_كونتينير": "pytest_container.runtime.OciRuntimeABC.inspect_container",
    "بيتيست_كونتينير_رونتيم_وسي_رونتيم_أساس": "pytest_container.runtime.OciRuntimeBase",
    "بيتيست_كونتينير_رونتيم_وسي_رونتيم_أساس_جلب_يماج_حجم": "pytest_container.runtime.OciRuntimeBase.get_image_size",
    "بيتيست_كونتينير_رونتيم_وسي_رونتيم_أساس_جلب_يماج_يد_فروم_يدفيل": "pytest_container.runtime.OciRuntimeBase.get_image_id_from_iidfile",
    "بيتيست_كونتينير_كونتينير_إنشاء_هوست_بورت_بورت_فوروارد": "pytest_container.container.create_host_port_port_forward",
    "بيتيست_كونتينير_كونتينير_بيند_ماونت": "pytest_container.container.BindMount",
    "بيتيست_كونتينير_كونتينير_بيند_ماونت_كريتور": "pytest_container.container.BindMountCreator",
    "بيتيست_كونتينير_كونتينير_جلب_فولوم_كريتور": "pytest_container.container.get_volume_creator",
    "بيتيست_كونتينير_كونتينير_ديريفيد_كونتينير": "pytest_container.container.DerivedContainer",
    "بيتيست_كونتينير_كونتينير_ديريفيد_كونتينير_بريبار_كونتينير": "pytest_container.container.DerivedContainer.prepare_container",
    "بيتيست_كونتينير_كونتينير_ديريفيد_كونتينير_جلب_أساس": "pytest_container.container.DerivedContainer.get_base",
    "بيتيست_كونتينير_كونتينير_فولوم_علم": "pytest_container.container.VolumeFlag",
    "بيتيست_كونتينير_كونتينير_فولوم_كريتور": "pytest_container.container.VolumeCreator",
    "بيتيست_كونتينير_كونتينير_قفل_هوست_بورت_سيرتش": "pytest_container.container.lock_host_port_search",
    "بيتيست_كونتينير_كونتينير_كونتينير": "pytest_container.container.Container",
    "بيتيست_كونتينير_كونتينير_كونتينير_أساس": "pytest_container.container.ContainerBase",
    "بيتيست_كونتينير_كونتينير_كونتينير_أساس_ABC": "pytest_container.container.ContainerBaseABC",
    "بيتيست_كونتينير_كونتينير_كونتينير_أساس_ABC_بريبار_كونتينير": "pytest_container.container.ContainerBaseABC.prepare_container",
    "بيتيست_كونتينير_كونتينير_كونتينير_أساس_ABC_جلب_أساس": "pytest_container.container.ContainerBaseABC.get_base",
    "بيتيست_كونتينير_كونتينير_كونتينير_أساس_جلب_لاونتش_كمد": "pytest_container.container.ContainerBase.get_launch_cmd",
    "بيتيست_كونتينير_كونتينير_كونتينير_إلى_بيتيست_بارام": "pytest_container.container.container_to_pytest_param",
    "بيتيست_كونتينير_كونتينير_كونتينير_اند_ماركس_فروم_بيتيست_بارام": "pytest_container.container.container_and_marks_from_pytest_param",
    "بيتيست_كونتينير_كونتينير_كونتينير_بريبار_كونتينير": "pytest_container.container.Container.prepare_container",
    "بيتيست_كونتينير_كونتينير_كونتينير_بول_كونتينير": "pytest_container.container.Container.pull_container",
    "بيتيست_كونتينير_كونتينير_كونتينير_بيانات": "pytest_container.container.ContainerData",
    "بيتيست_كونتينير_كونتينير_كونتينير_بيانات_اقرأ_كونتينير_لوجس": "pytest_container.container.ContainerData.read_container_logs",
    "بيتيست_كونتينير_كونتينير_كونتينير_جلب_أساس": "pytest_container.container.Container.get_base",
    "بيتيست_كونتينير_كونتينير_كونتينير_فروم_بيتيست_بارام": "pytest_container.container.container_from_pytest_param",
    "بيتيست_كونتينير_كونتينير_كونتينير_فولوم": "pytest_container.container.ContainerVolume",
    "بيتيست_كونتينير_كونتينير_كونتينير_فولوم_أساس": "pytest_container.container.ContainerVolumeBase",
    "بيتيست_كونتينير_كونتينير_كونتينير_لاونتشير": "pytest_container.container.ContainerLauncher",
    "بيتيست_كونتينير_كونتينير_كونتينير_لاونتشير_فروم_بيتيستكونفيج": "pytest_container.container.ContainerLauncher.from_pytestconfig",
    "بيتيست_كونتينير_كونتينير_كونتينير_لاونتشير_لاونتش_كونتينير": "pytest_container.container.ContainerLauncher.launch_container",
    "بيتيست_كونتينير_كونتينير_يماج_فورمات": "pytest_container.container.ImageFormat",
    "بيتيست_كونتينير_كونتينير_ينتريبوينت_سيليكتيون": "pytest_container.container.EntrypointSelection",
    "بيتيست_كونتينير_هيلبيرس_أضف_تسجيل_ليفيل_خيارات": "pytest_container.helpers.add_logging_level_options",
    "بيتيست_كونتينير_هيلبيرس_أضف_يكسترا_شغّل_اند_بويلد_ارجس_خيارات": "pytest_container.helpers.add_extra_run_and_build_args_options",
    "بيتيست_كونتينير_هيلبيرس_اوتو_كونتينير_باراميتريز": "pytest_container.helpers.auto_container_parametrize",
    "بيتيست_كونتينير_هيلبيرس_جلب_دائماً_بول_خيار": "pytest_container.helpers.get_always_pull_option",
    "بيتيست_كونتينير_هيلبيرس_جلب_يكسترا_بود_إنشاء_ارجس": "pytest_container.helpers.get_extra_pod_create_args",
    "بيتيست_كونتينير_هيلبيرس_جلب_يكسترا_بويلد_ارجس": "pytest_container.helpers.get_extra_build_args",
    "بيتيست_كونتينير_هيلبيرس_جلب_يكسترا_شغّل_ارجس": "pytest_container.helpers.get_extra_run_args",
    "بيتيست_كونتينير_هيلبيرس_ضبط_تسجيل_ليفيل_فروم_كلي_ارجس": "pytest_container.helpers.set_logging_level_from_cli_args",
    "بيتيست_كونتينير_ينسبيكت_إعداد": "pytest_container.inspect.Config",
    "بيتيست_كونتينير_ينسبيكت_بورت_فورواردينج": "pytest_container.inspect.PortForwarding",
    "بيتيست_كونتينير_ينسبيكت_بيند_ماونت": "pytest_container.inspect.BindMount",
    "بيتيست_كونتينير_ينسبيكت_فولوم_ماونت": "pytest_container.inspect.VolumeMount",
    "بيتيست_كونتينير_ينسبيكت_كونتينير_حالة": "pytest_container.inspect.ContainerState",
    "بيتيست_كونتينير_ينسبيكت_كونتينير_نيتورك_سيتينجس": "pytest_container.inspect.ContainerNetworkSettings",
    "بيتيست_كونتينير_ينسبيكت_كونتينير_هيلث": "pytest_container.inspect.ContainerHealth",
    "بيتيست_كونتينير_ينسبيكت_كونتينير_ينسبيكت": "pytest_container.inspect.ContainerInspect",
    "بيتيست_كونتينير_ينسبيكت_كونتينير_ينسبيكت_هيلث_تشيك": "pytest_container.inspect.ContainerInspectHealthCheck",
    "بيتيست_كونتينير_ينسبيكت_ماونت": "pytest_container.inspect.Mount",
    "بيتيست_كونتينير_ينسبيكت_نيتورك_بروتوكول": "pytest_container.inspect.NetworkProtocol",
    "بيتيست_كونتينير_ينسبيكت_هيلث_تشيك": "pytest_container.inspect.HealthCheck",
    "بيتيست_كونتينير_ينسبيكت_هيلث_تشيك_فروم_كونتينير_ينسبيكت": "pytest_container.inspect.HealthCheck.from_container_inspect",
}

PYTEST_CONTAINER_CONSTS = {
    "بيتيست_كونتينير_بلوجين_PIPE": "pytest_container.plugin.PIPE",
    "بيتيست_كونتينير_رونتيم_TYPE_تشيكينج": "pytest_container.runtime.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_container', 'pytest_container.build', 'pytest_container.container', 'pytest_container.helpers', 'pytest_container.inspect', 'pytest_container.logging', 'pytest_container.plugin', 'pytest_container.pod', 'pytest_container.runtime']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_container)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_CONTAINER_HELP = [
    "# pytest_container - مكتبة pytest_container للغة APL",
]

_PYTEST_CONTAINER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_container_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_CONTAINER_CONSTS:
        return PYTEST_CONTAINER_CONSTS[word]
    if word in PYTEST_CONTAINER_FUNCS:
        return PYTEST_CONTAINER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_CONTAINER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_CONTAINER_TOKEN.sub(_pytest_container_replace, text)
