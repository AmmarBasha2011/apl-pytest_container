# مكتبة pytest_container للغة APL

مكتبة pytest_container للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_container`.

## التثبيت

```
عمار مكتبة تحميل pytest_container
```

أو من داخل مشروعك:

```apl
استورد pytest_container
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_container`، فلازم تكون متسطبة:

```
pip install pytest-container
```

## الكلمات اللي بتضيفها

**85 عنصراً عربياً** (الدوال: 83، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_كونتينير_بود_بود` | `pytest_container.pod.Pod` | دالة |
| `بيتيست_كونتينير_بود_بود_بيانات` | `pytest_container.pod.PodData` | دالة |
| `بيتيست_كونتينير_بود_بود_فروم_بيتيست_بارام` | `pytest_container.pod.pod_from_pytest_param` | دالة |
| `بيتيست_كونتينير_بود_بود_لاونتشير` | `pytest_container.pod.PodLauncher` | دالة |
| `بيتيست_كونتينير_بود_بود_لاونتشير_فروم_بيتيستكونفيج` | `pytest_container.pod.PodLauncher.from_pytestconfig` | دالة |
| `بيتيست_كونتينير_بود_بود_لاونتشير_لاونتش_بود` | `pytest_container.pod.PodLauncher.launch_pod` | دالة |
| `بيتيست_كونتينير_بود_ينفرا_كونتينير_يد_فروم_بود_ينسبيكت` | `pytest_container.pod.infra_container_id_from_pod_inspect` | دالة |
| `بيتيست_كونتينير_بويلد_جيت_ريبوسيتوري_بويلد` | `pytest_container.build.GitRepositoryBuild` | دالة |
| `بيتيست_كونتينير_بويلد_مولتي_ستاج_بويلد` | `pytest_container.build.MultiStageBuild` | دالة |
| `بيتيست_كونتينير_بويلد_مولتي_ستاج_بويلد_بريبار_بويلد` | `pytest_container.build.MultiStageBuild.prepare_build` | دالة |
| `بيتيست_كونتينير_بويلد_مولتي_ستاج_بويلد_بويلد` | `pytest_container.build.MultiStageBuild.build` | دالة |
| `بيتيست_كونتينير_بويلد_مولتي_ستاج_بويلد_شغّل_بويلد_ستيب` | `pytest_container.build.MultiStageBuild.run_build_step` | دالة |
| `بيتيست_كونتينير_تسجيل_ضبط_ينتيرنال_تسجيل_ليفيل` | `pytest_container.logging.set_internal_logging_level` | دالة |
| `بيتيست_كونتينير_رونتيم_إلى_بارام_ميكسين` | `pytest_container.runtime.ToParamMixin` | دالة |
| `بيتيست_كونتينير_رونتيم_إلى_بارام_ميكسين_إلى_بيتيست_بارام` | `pytest_container.runtime.ToParamMixin.to_pytest_param` | دالة |
| `بيتيست_كونتينير_رونتيم_بودمان_رونتيم` | `pytest_container.runtime.PodmanRuntime` | دالة |
| `بيتيست_كونتينير_رونتيم_بودمان_رونتيم_سوبورتس_هيلثتشيك_ينهيريت_فروم_أساس` | `pytest_container.runtime.PodmanRuntime.supports_healthcheck_inherit_from_base` | دالة |
| `بيتيست_كونتينير_رونتيم_بودمان_رونتيم_فيرسيون` | `pytest_container.runtime.PodmanRuntime.version` | دالة |
| `بيتيست_كونتينير_رونتيم_بودمان_رونتيم_ينسبيكت_كونتينير` | `pytest_container.runtime.PodmanRuntime.inspect_container` | دالة |
| `بيتيست_كونتينير_رونتيم_جلب_سيليكتيد_رونتيم` | `pytest_container.runtime.get_selected_runtime` | دالة |
| `بيتيست_كونتينير_رونتيم_دوكير_رونتيم` | `pytest_container.runtime.DockerRuntime` | دالة |
| `بيتيست_كونتينير_رونتيم_دوكير_رونتيم_فيرسيون` | `pytest_container.runtime.DockerRuntime.version` | دالة |
| `بيتيست_كونتينير_رونتيم_دوكير_رونتيم_ينسبيكت_كونتينير` | `pytest_container.runtime.DockerRuntime.inspect_container` | دالة |
| `بيتيست_كونتينير_رونتيم_فيرسيون` | `pytest_container.runtime.Version` | دالة |
| `بيتيست_كونتينير_رونتيم_فيرسيون_بارس` | `pytest_container.runtime.Version.parse` | دالة |
| `بيتيست_كونتينير_رونتيم_وسي_رونتيم_ABC` | `pytest_container.runtime.OciRuntimeABC` | دالة |
| `بيتيست_كونتينير_رونتيم_وسي_رونتيم_ABC_جلب_كونتينير_هيلث` | `pytest_container.runtime.OciRuntimeABC.get_container_health` | دالة |
| `بيتيست_كونتينير_رونتيم_وسي_رونتيم_ABC_ينسبيكت_كونتينير` | `pytest_container.runtime.OciRuntimeABC.inspect_container` | دالة |
| `بيتيست_كونتينير_رونتيم_وسي_رونتيم_أساس` | `pytest_container.runtime.OciRuntimeBase` | دالة |
| `بيتيست_كونتينير_رونتيم_وسي_رونتيم_أساس_جلب_يماج_حجم` | `pytest_container.runtime.OciRuntimeBase.get_image_size` | دالة |
| `بيتيست_كونتينير_رونتيم_وسي_رونتيم_أساس_جلب_يماج_يد_فروم_يدفيل` | `pytest_container.runtime.OciRuntimeBase.get_image_id_from_iidfile` | دالة |
| `بيتيست_كونتينير_كونتينير_إنشاء_هوست_بورت_بورت_فوروارد` | `pytest_container.container.create_host_port_port_forward` | دالة |
| `بيتيست_كونتينير_كونتينير_بيند_ماونت` | `pytest_container.container.BindMount` | دالة |
| `بيتيست_كونتينير_كونتينير_بيند_ماونت_كريتور` | `pytest_container.container.BindMountCreator` | دالة |
| `بيتيست_كونتينير_كونتينير_جلب_فولوم_كريتور` | `pytest_container.container.get_volume_creator` | دالة |
| `بيتيست_كونتينير_كونتينير_ديريفيد_كونتينير` | `pytest_container.container.DerivedContainer` | دالة |
| `بيتيست_كونتينير_كونتينير_ديريفيد_كونتينير_بريبار_كونتينير` | `pytest_container.container.DerivedContainer.prepare_container` | دالة |
| `بيتيست_كونتينير_كونتينير_ديريفيد_كونتينير_جلب_أساس` | `pytest_container.container.DerivedContainer.get_base` | دالة |
| `بيتيست_كونتينير_كونتينير_فولوم_علم` | `pytest_container.container.VolumeFlag` | دالة |
| `بيتيست_كونتينير_كونتينير_فولوم_كريتور` | `pytest_container.container.VolumeCreator` | دالة |
| `بيتيست_كونتينير_كونتينير_قفل_هوست_بورت_سيرتش` | `pytest_container.container.lock_host_port_search` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير` | `pytest_container.container.Container` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_أساس` | `pytest_container.container.ContainerBase` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_أساس_ABC` | `pytest_container.container.ContainerBaseABC` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_أساس_ABC_بريبار_كونتينير` | `pytest_container.container.ContainerBaseABC.prepare_container` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_أساس_ABC_جلب_أساس` | `pytest_container.container.ContainerBaseABC.get_base` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_أساس_جلب_لاونتش_كمد` | `pytest_container.container.ContainerBase.get_launch_cmd` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_إلى_بيتيست_بارام` | `pytest_container.container.container_to_pytest_param` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_اند_ماركس_فروم_بيتيست_بارام` | `pytest_container.container.container_and_marks_from_pytest_param` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_بريبار_كونتينير` | `pytest_container.container.Container.prepare_container` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_بول_كونتينير` | `pytest_container.container.Container.pull_container` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_بيانات` | `pytest_container.container.ContainerData` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_بيانات_اقرأ_كونتينير_لوجس` | `pytest_container.container.ContainerData.read_container_logs` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_جلب_أساس` | `pytest_container.container.Container.get_base` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_فروم_بيتيست_بارام` | `pytest_container.container.container_from_pytest_param` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_فولوم` | `pytest_container.container.ContainerVolume` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_فولوم_أساس` | `pytest_container.container.ContainerVolumeBase` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_لاونتشير` | `pytest_container.container.ContainerLauncher` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_لاونتشير_فروم_بيتيستكونفيج` | `pytest_container.container.ContainerLauncher.from_pytestconfig` | دالة |
| `بيتيست_كونتينير_كونتينير_كونتينير_لاونتشير_لاونتش_كونتينير` | `pytest_container.container.ContainerLauncher.launch_container` | دالة |
| `بيتيست_كونتينير_كونتينير_يماج_فورمات` | `pytest_container.container.ImageFormat` | دالة |
| `بيتيست_كونتينير_كونتينير_ينتريبوينت_سيليكتيون` | `pytest_container.container.EntrypointSelection` | دالة |
| `بيتيست_كونتينير_هيلبيرس_أضف_تسجيل_ليفيل_خيارات` | `pytest_container.helpers.add_logging_level_options` | دالة |
| `بيتيست_كونتينير_هيلبيرس_أضف_يكسترا_شغّل_اند_بويلد_ارجس_خيارات` | `pytest_container.helpers.add_extra_run_and_build_args_options` | دالة |
| `بيتيست_كونتينير_هيلبيرس_اوتو_كونتينير_باراميتريز` | `pytest_container.helpers.auto_container_parametrize` | دالة |
| `بيتيست_كونتينير_هيلبيرس_جلب_دائماً_بول_خيار` | `pytest_container.helpers.get_always_pull_option` | دالة |
| `بيتيست_كونتينير_هيلبيرس_جلب_يكسترا_بود_إنشاء_ارجس` | `pytest_container.helpers.get_extra_pod_create_args` | دالة |
| `بيتيست_كونتينير_هيلبيرس_جلب_يكسترا_بويلد_ارجس` | `pytest_container.helpers.get_extra_build_args` | دالة |
| `بيتيست_كونتينير_هيلبيرس_جلب_يكسترا_شغّل_ارجس` | `pytest_container.helpers.get_extra_run_args` | دالة |
| `بيتيست_كونتينير_هيلبيرس_ضبط_تسجيل_ليفيل_فروم_كلي_ارجس` | `pytest_container.helpers.set_logging_level_from_cli_args` | دالة |
| `بيتيست_كونتينير_ينسبيكت_إعداد` | `pytest_container.inspect.Config` | دالة |
| `بيتيست_كونتينير_ينسبيكت_بورت_فورواردينج` | `pytest_container.inspect.PortForwarding` | دالة |
| `بيتيست_كونتينير_ينسبيكت_بيند_ماونت` | `pytest_container.inspect.BindMount` | دالة |
| `بيتيست_كونتينير_ينسبيكت_فولوم_ماونت` | `pytest_container.inspect.VolumeMount` | دالة |
| `بيتيست_كونتينير_ينسبيكت_كونتينير_حالة` | `pytest_container.inspect.ContainerState` | دالة |
| `بيتيست_كونتينير_ينسبيكت_كونتينير_نيتورك_سيتينجس` | `pytest_container.inspect.ContainerNetworkSettings` | دالة |
| `بيتيست_كونتينير_ينسبيكت_كونتينير_هيلث` | `pytest_container.inspect.ContainerHealth` | دالة |
| `بيتيست_كونتينير_ينسبيكت_كونتينير_ينسبيكت` | `pytest_container.inspect.ContainerInspect` | دالة |
| `بيتيست_كونتينير_ينسبيكت_كونتينير_ينسبيكت_هيلث_تشيك` | `pytest_container.inspect.ContainerInspectHealthCheck` | دالة |
| `بيتيست_كونتينير_ينسبيكت_ماونت` | `pytest_container.inspect.Mount` | دالة |
| `بيتيست_كونتينير_ينسبيكت_نيتورك_بروتوكول` | `pytest_container.inspect.NetworkProtocol` | دالة |
| `بيتيست_كونتينير_ينسبيكت_هيلث_تشيك` | `pytest_container.inspect.HealthCheck` | دالة |
| `بيتيست_كونتينير_ينسبيكت_هيلث_تشيك_فروم_كونتينير_ينسبيكت` | `pytest_container.inspect.HealthCheck.from_container_inspect` | دالة |
| `بيتيست_كونتينير_بلوجين_PIPE` | `pytest_container.plugin.PIPE` | ثابت |
| `بيتيست_كونتينير_رونتيم_TYPE_تشيكينج` | `pytest_container.runtime.TYPE_CHECKING` | ثابت |
