"""مولّد تلقائياً — مكتبة sdbus لـ APL.

مكتبة sdbus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sdbus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SDBUS_FUNCS = {
    "سدبوس_افتراضي_بوس_افتراضي_بوس_TL_ستوراج": "sdbus.default_bus.DefaultBusTLStorage",
    "سدبوس_افتراضي_بوس_جلب_افتراضي_بوس": "sdbus.default_bus.get_default_bus",
    "سدبوس_افتراضي_بوس_ريكويست_افتراضي_بوس_اسم": "sdbus.default_bus.request_default_bus_name",
    "سدبوس_افتراضي_بوس_ريكويست_افتراضي_بوس_اسم_اسينك": "sdbus.default_bus.request_default_bus_name_async",
    "سدبوس_افتراضي_بوس_ضبط_افتراضي_بوس": "sdbus.default_bus.set_default_bus",
    "سدبوس_افتراضي_بوس_ضبط_كونتيكست_افتراضي_بوس": "sdbus.default_bus.set_context_default_bus",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_دبوس_باوند_بروبيرتي_اسينك_أساس": "sdbus.dbus_proxy_async_property.DbusBoundPropertyAsyncBase",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_دبوس_باوند_بروبيرتي_اسينك_أساس_جلب_اسينك": "sdbus.dbus_proxy_async_property.DbusBoundPropertyAsyncBase.get_async",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_دبوس_باوند_بروبيرتي_اسينك_أساس_ضبط_اسينك": "sdbus.dbus_proxy_async_property.DbusBoundPropertyAsyncBase.set_async",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_دبوس_بروبيرتي_اسينك": "sdbus.dbus_proxy_async_property.DbusPropertyAsync",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_دبوس_بروبيرتي_اسينك_2": "sdbus.dbus_proxy_async_property.dbus_property_async",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_دبوس_بروبيرتي_اسينك_سيتير": "sdbus.dbus_proxy_async_property.DbusPropertyAsync.setter",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_دبوس_بروبيرتي_اسينك_سيتير_بريفات": "sdbus.dbus_proxy_async_property.DbusPropertyAsync.setter_private",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_دبوس_بروبيرتي_اسينك_وفيريد": "sdbus.dbus_proxy_async_property.dbus_property_async_override",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_دبوس_بروكسي_بروبيرتي_اسينك": "sdbus.dbus_proxy_async_property.DbusProxyPropertyAsync",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_دبوس_بروكسي_بروبيرتي_اسينك_جلب_اسينك": "sdbus.dbus_proxy_async_property.DbusProxyPropertyAsync.get_async",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_دبوس_بروكسي_بروبيرتي_اسينك_ضبط_اسينك": "sdbus.dbus_proxy_async_property.DbusProxyPropertyAsync.set_async",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_دبوس_لوكال_بروبيرتي_اسينك": "sdbus.dbus_proxy_async_property.DbusLocalPropertyAsync",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_دبوس_لوكال_بروبيرتي_اسينك_جلب_اسينك": "sdbus.dbus_proxy_async_property.DbusLocalPropertyAsync.get_async",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_دبوس_لوكال_بروبيرتي_اسينك_ضبط_اسينك": "sdbus.dbus_proxy_async_property.DbusLocalPropertyAsync.set_async",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_باوند_سيجنال_اسينك_أساس": "sdbus.dbus_proxy_async_signal.DbusBoundSignalAsyncBase",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_باوند_سيجنال_اسينك_أساس_كاتش": "sdbus.dbus_proxy_async_signal.DbusBoundSignalAsyncBase.catch",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_باوند_سيجنال_اسينك_أساس_كاتش_انيوهير": "sdbus.dbus_proxy_async_signal.DbusBoundSignalAsyncBase.catch_anywhere",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_باوند_سيجنال_اسينك_أساس_يميت": "sdbus.dbus_proxy_async_signal.DbusBoundSignalAsyncBase.emit",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_بروكسي_سيجنال_اسينك": "sdbus.dbus_proxy_async_signal.DbusProxySignalAsync",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_بروكسي_سيجنال_اسينك_كاتش": "sdbus.dbus_proxy_async_signal.DbusProxySignalAsync.catch",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_بروكسي_سيجنال_اسينك_كاتش_انيوهير": "sdbus.dbus_proxy_async_signal.DbusProxySignalAsync.catch_anywhere",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_بروكسي_سيجنال_اسينك_يميت": "sdbus.dbus_proxy_async_signal.DbusProxySignalAsync.emit",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_سيجنال_اسينك": "sdbus.dbus_proxy_async_signal.DbusSignalAsync",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_سيجنال_اسينك_2": "sdbus.dbus_proxy_async_signal.dbus_signal_async",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_سيجنال_اسينك_كاتش_انيوهير": "sdbus.dbus_proxy_async_signal.DbusSignalAsync.catch_anywhere",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_لوكال_سيجنال_اسينك": "sdbus.dbus_proxy_async_signal.DbusLocalSignalAsync",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_لوكال_سيجنال_اسينك_كاتش": "sdbus.dbus_proxy_async_signal.DbusLocalSignalAsync.catch",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_لوكال_سيجنال_اسينك_كاتش_انيوهير": "sdbus.dbus_proxy_async_signal.DbusLocalSignalAsync.catch_anywhere",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_دبوس_لوكال_سيجنال_اسينك_يميت": "sdbus.dbus_proxy_async_signal.DbusLocalSignalAsync.emit",
    "سدبوس_دبوس_بروكسي_اسينك_ميثود_جلب_كورينت_ميساج": "sdbus.dbus_proxy_async_method.get_current_message",
    "سدبوس_دبوس_بروكسي_اسينك_ميثود_دبوس_باوند_ميثود_اسينك_أساس": "sdbus.dbus_proxy_async_method.DbusBoundMethodAsyncBase",
    "سدبوس_دبوس_بروكسي_اسينك_ميثود_دبوس_بروكسي_ميثود_اسينك": "sdbus.dbus_proxy_async_method.DbusProxyMethodAsync",
    "سدبوس_دبوس_بروكسي_اسينك_ميثود_دبوس_لوكال_ميثود_اسينك": "sdbus.dbus_proxy_async_method.DbusLocalMethodAsync",
    "سدبوس_دبوس_بروكسي_اسينك_ميثود_دبوس_ميثود_اسينك": "sdbus.dbus_proxy_async_method.DbusMethodAsync",
    "سدبوس_دبوس_بروكسي_اسينك_ميثود_دبوس_ميثود_اسينك_2": "sdbus.dbus_proxy_async_method.dbus_method_async",
    "سدبوس_دبوس_بروكسي_اسينك_ميثود_دبوس_ميثود_اسينك_وفيريد": "sdbus.dbus_proxy_async_method.dbus_method_async_override",
    "سدبوس_دبوس_بروكسي_اسينك_وبجيكت_ماناجير_دبوس_وبجيكت_ماناجير_يكسبورت_هاندل": "sdbus.dbus_proxy_async_object_manager.DbusObjectManagerExportHandle",
    "سدبوس_دبوس_بروكسي_اسينك_وبجيكت_ماناجير_دبوس_وبجيكت_ماناجير_يكسبورت_هاندل_إيقاف": "sdbus.dbus_proxy_async_object_manager.DbusObjectManagerExportHandle.stop",
    "سدبوس_دبوس_بروكسي_اسينك_وبجيكت_ماناجير_دبوس_وبجيكت_ماناجير_ينتيرفاك_اسينك": "sdbus.dbus_proxy_async_object_manager.DbusObjectManagerInterfaceAsync",
    "سدبوس_دبوس_بروكسي_اسينك_وبجيكت_ماناجير_دبوس_وبجيكت_ماناجير_ينتيرفاك_اسينك_احذف_ماناجيد_وبجيكت": "sdbus.dbus_proxy_async_object_manager.DbusObjectManagerInterfaceAsync.remove_managed_object",
    "سدبوس_دبوس_بروكسي_اسينك_وبجيكت_ماناجير_دبوس_وبجيكت_ماناجير_ينتيرفاك_اسينك_جلب_ماناجيد_وبجيكتس": "sdbus.dbus_proxy_async_object_manager.DbusObjectManagerInterfaceAsync.get_managed_objects",
    "سدبوس_دبوس_بروكسي_اسينك_وبجيكت_ماناجير_دبوس_وبجيكت_ماناجير_ينتيرفاك_اسينك_يكسبورت_إلى_دبوس": "sdbus.dbus_proxy_async_object_manager.DbusObjectManagerInterfaceAsync.export_to_dbus",
    "سدبوس_دبوس_بروكسي_اسينك_وبجيكت_ماناجير_دبوس_وبجيكت_ماناجير_ينتيرفاك_اسينك_يكسبورت_ويث_ماناجير": "sdbus.dbus_proxy_async_object_manager.DbusObjectManagerInterfaceAsync.export_with_manager",
    "سدبوس_دبوس_بروكسي_اسينك_وبجيكت_ماناجير_دبوس_وبجيكت_ماناجير_ينتيرفاك_اسينك_ينتيرفاسيس_اديد": "sdbus.dbus_proxy_async_object_manager.DbusObjectManagerInterfaceAsync.interfaces_added",
    "سدبوس_دبوس_بروكسي_اسينك_وبجيكت_ماناجير_دبوس_وبجيكت_ماناجير_ينتيرفاك_اسينك_ينتيرفاسيس_ريموفيد": "sdbus.dbus_proxy_async_object_manager.DbusObjectManagerInterfaceAsync.interfaces_removed",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاسيس_دبوس_بروبيرتيس_ينتيرفاك_اسينك": "sdbus.dbus_proxy_async_interfaces.DbusPropertiesInterfaceAsync",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاسيس_دبوس_بروبيرتيس_ينتيرفاك_اسينك_بروبيرتيس_تشانجيد": "sdbus.dbus_proxy_async_interfaces.DbusPropertiesInterfaceAsync.properties_changed",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاسيس_دبوس_بروبيرتيس_ينتيرفاك_اسينك_بروبيرتيس_جلب_كل_قاموس": "sdbus.dbus_proxy_async_interfaces.DbusPropertiesInterfaceAsync.properties_get_all_dict",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاسيس_دبوس_بير_ينتيرفاك_اسينك": "sdbus.dbus_proxy_async_interfaces.DbusPeerInterfaceAsync",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاسيس_دبوس_بير_ينتيرفاك_اسينك_دبوس_بينج": "sdbus.dbus_proxy_async_interfaces.DbusPeerInterfaceAsync.dbus_ping",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاسيس_دبوس_بير_ينتيرفاك_اسينك_دبوس_ماتشين_يد": "sdbus.dbus_proxy_async_interfaces.DbusPeerInterfaceAsync.dbus_machine_id",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاسيس_دبوس_ينتروسبيكتابل_اسينك": "sdbus.dbus_proxy_async_interfaces.DbusIntrospectableAsync",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاسيس_دبوس_ينتروسبيكتابل_اسينك_دبوس_ينتروسبيكت": "sdbus.dbus_proxy_async_interfaces.DbusIntrospectableAsync.dbus_introspect",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاسيس_دبوس_ينتيرفاك_كومون_اسينك": "sdbus.dbus_proxy_async_interfaces.DbusInterfaceCommonAsync",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاك_أساس_دبوس_يكسبورت_هاندل": "sdbus.dbus_proxy_async_interface_base.DbusExportHandle",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاك_أساس_دبوس_يكسبورت_هاندل_إيقاف": "sdbus.dbus_proxy_async_interface_base.DbusExportHandle.stop",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاك_أساس_دبوس_ينتيرفاك_أساس_اسينك": "sdbus.dbus_proxy_async_interface_base.DbusInterfaceBaseAsync",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاك_أساس_دبوس_ينتيرفاك_أساس_اسينك_بدء_سيرفينج": "sdbus.dbus_proxy_async_interface_base.DbusInterfaceBaseAsync.start_serving",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاك_أساس_دبوس_ينتيرفاك_أساس_اسينك_جديد_بروكسي": "sdbus.dbus_proxy_async_interface_base.DbusInterfaceBaseAsync.new_proxy",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاك_أساس_دبوس_ينتيرفاك_أساس_اسينك_جديد_كونيكت": "sdbus.dbus_proxy_async_interface_base.DbusInterfaceBaseAsync.new_connect",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاك_أساس_دبوس_ينتيرفاك_أساس_اسينك_يكسبورت_إلى_دبوس": "sdbus.dbus_proxy_async_interface_base.DbusInterfaceBaseAsync.export_to_dbus",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاك_أساس_دبوس_ينتيرفاك_ميتا_اسينك": "sdbus.dbus_proxy_async_interface_base.DbusInterfaceMetaAsync",
    "سدبوس_دبوس_بروكسي_تزامن_بروبيرتي_دبوس_بروبيرتي": "sdbus.dbus_proxy_sync_property.dbus_property",
    "سدبوس_دبوس_بروكسي_تزامن_بروبيرتي_دبوس_بروبيرتي_تزامن": "sdbus.dbus_proxy_sync_property.DbusPropertySync",
    "سدبوس_دبوس_بروكسي_تزامن_ميثود_دبوس_لوكال_ميثود_تزامن": "sdbus.dbus_proxy_sync_method.DbusLocalMethodSync",
    "سدبوس_دبوس_بروكسي_تزامن_ميثود_دبوس_ميثود": "sdbus.dbus_proxy_sync_method.dbus_method",
    "سدبوس_دبوس_بروكسي_تزامن_ميثود_دبوس_ميثود_تزامن": "sdbus.dbus_proxy_sync_method.DbusMethodSync",
    "سدبوس_دبوس_بروكسي_تزامن_ينتيرفاسيس_دبوس_بروبيرتيس_ينتيرفاك": "sdbus.dbus_proxy_sync_interfaces.DbusPropertiesInterface",
    "سدبوس_دبوس_بروكسي_تزامن_ينتيرفاسيس_دبوس_بروبيرتيس_ينتيرفاك_بروبيرتيس_جلب_كل_قاموس": "sdbus.dbus_proxy_sync_interfaces.DbusPropertiesInterface.properties_get_all_dict",
    "سدبوس_دبوس_بروكسي_تزامن_ينتيرفاسيس_دبوس_بير_ينتيرفاك": "sdbus.dbus_proxy_sync_interfaces.DbusPeerInterface",
    "سدبوس_دبوس_بروكسي_تزامن_ينتيرفاسيس_دبوس_بير_ينتيرفاك_دبوس_بينج": "sdbus.dbus_proxy_sync_interfaces.DbusPeerInterface.dbus_ping",
    "سدبوس_دبوس_بروكسي_تزامن_ينتيرفاسيس_دبوس_بير_ينتيرفاك_دبوس_ماتشين_يد": "sdbus.dbus_proxy_sync_interfaces.DbusPeerInterface.dbus_machine_id",
    "سدبوس_دبوس_بروكسي_تزامن_ينتيرفاسيس_دبوس_وبجيكت_ماناجير_ينتيرفاك": "sdbus.dbus_proxy_sync_interfaces.DbusObjectManagerInterface",
    "سدبوس_دبوس_بروكسي_تزامن_ينتيرفاسيس_دبوس_وبجيكت_ماناجير_ينتيرفاك_جلب_ماناجيد_وبجيكتس": "sdbus.dbus_proxy_sync_interfaces.DbusObjectManagerInterface.get_managed_objects",
    "سدبوس_دبوس_بروكسي_تزامن_ينتيرفاسيس_دبوس_ينتروسبيكتابل": "sdbus.dbus_proxy_sync_interfaces.DbusIntrospectable",
    "سدبوس_دبوس_بروكسي_تزامن_ينتيرفاسيس_دبوس_ينتروسبيكتابل_دبوس_ينتروسبيكت": "sdbus.dbus_proxy_sync_interfaces.DbusIntrospectable.dbus_introspect",
    "سدبوس_دبوس_بروكسي_تزامن_ينتيرفاسيس_دبوس_ينتيرفاك_كومون": "sdbus.dbus_proxy_sync_interfaces.DbusInterfaceCommon",
    "سدبوس_دبوس_بروكسي_تزامن_ينتيرفاك_أساس_دبوس_ينتيرفاك_أساس": "sdbus.dbus_proxy_sync_interface_base.DbusInterfaceBase",
    "سدبوس_دبوس_بروكسي_تزامن_ينتيرفاك_أساس_دبوس_ينتيرفاك_ميتا_تزامن": "sdbus.dbus_proxy_sync_interface_base.DbusInterfaceMetaSync",
    "سدبوس_دبوس_كومون_فونكس_سناك_كاس_إلى_كاميل_كاس": "sdbus.dbus_common_funcs.snake_case_to_camel_case",
    "سدبوس_دبوس_كومون_فونكس_عدد_بيتس": "sdbus.dbus_common_funcs.count_bits",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_باوند_اسينك": "sdbus.dbus_common_elements.DbusBoundAsync",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_باوند_تزامن": "sdbus.dbus_common_elements.DbusBoundSync",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_بروبيرتي_كومون": "sdbus.dbus_common_elements.DbusPropertyCommon",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_بروبيرتي_وفيريد": "sdbus.dbus_common_elements.DbusPropertyOverride",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_بروبيرتي_وفيريد_سيتير": "sdbus.dbus_common_elements.DbusPropertyOverride.setter",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_بروبيرتي_وفيريد_سيتير_بريفات": "sdbus.dbus_common_elements.DbusPropertyOverride.setter_private",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_ريموت_وبجيكت_ميتا": "sdbus.dbus_common_elements.DbusRemoteObjectMeta",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_سيجنال_كومون": "sdbus.dbus_common_elements.DbusSignalCommon",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_كلاس_ميتا": "sdbus.dbus_common_elements.DbusClassMeta",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_لوكال_وبجيكت_ميتا": "sdbus.dbus_common_elements.DbusLocalObjectMeta",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_ميثود_كومون": "sdbus.dbus_common_elements.DbusMethodCommon",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_ميثود_وفيريد": "sdbus.dbus_common_elements.DbusMethodOverride",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_ميمبير_اسينك": "sdbus.dbus_common_elements.DbusMemberAsync",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_ميمبير_تزامن": "sdbus.dbus_common_elements.DbusMemberSync",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_ميمبير_كومون": "sdbus.dbus_common_elements.DbusMemberCommon",
    "سدبوس_دبوس_كومون_يليمينتس_دبوس_ينتيرفاك_ميتا_كومون": "sdbus.dbus_common_elements.DbusInterfaceMetaCommon",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_IO_خطأ": "sdbus.dbus_exceptions.DbusIOError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ادريس_ين_وس_خطأ": "sdbus.dbus_exceptions.DbusAddressInUseError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_اسم_يملك_نو_ونير_خطأ": "sdbus.dbus_exceptions.DbusNameHasNoOwnerError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_اكسيس_دينيد_خطأ": "sdbus.dbus_exceptions.DbusAccessDeniedError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_اوث_فيليد_خطأ": "sdbus.dbus_exceptions.DbusAuthFailedError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_باد_ادريس_خطأ": "sdbus.dbus_exceptions.DbusBadAddressError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_بروبيرتي_اقرأ_فقط_خطأ": "sdbus.dbus_exceptions.DbusPropertyReadOnlyError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_خطأ_ميتا": "sdbus.dbus_exceptions.DbusErrorMeta",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ديسكونيكتيد_خطأ": "sdbus.dbus_exceptions.DbusDisconnectedError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_سيرفيك_ونكنون_خطأ": "sdbus.dbus_exceptions.DbusServiceUnknownError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_طابق_رول_نوت_فاوند": "sdbus.dbus_exceptions.DbusMatchRuleNotFound",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_طابق_رول_ينفاليد_خطأ": "sdbus.dbus_exceptions.DbusMatchRuleInvalidError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_فيليد_خطأ": "sdbus.dbus_exceptions.DbusFailedError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ليميتس_يكسيديد_خطأ": "sdbus.dbus_exceptions.DbusLimitsExceededError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ملف_نوت_فاوند_خطأ": "sdbus.dbus_exceptions.DbusFileNotFoundError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ملف_يكسيستس_خطأ": "sdbus.dbus_exceptions.DbusFileExistsError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_مهلة_خطأ": "sdbus.dbus_exceptions.DbusTimeoutError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_نو_ريبلي_خطأ": "sdbus.dbus_exceptions.DbusNoReplyError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_نو_سيرفير_خطأ": "sdbus.dbus_exceptions.DbusNoServerError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_نو_ميموري_خطأ": "sdbus.dbus_exceptions.DbusNoMemoryError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_نو_نيتورك_خطأ": "sdbus.dbus_exceptions.DbusNoNetworkError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_نوت_سوبورتيد_خطأ": "sdbus.dbus_exceptions.DbusNotSupportedError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ونكنون_بروبيرتي_خطأ": "sdbus.dbus_exceptions.DbusUnknownPropertyError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ونكنون_ميثود_خطأ": "sdbus.dbus_exceptions.DbusUnknownMethodError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ونكنون_وبجيكت_خطأ": "sdbus.dbus_exceptions.DbusUnknownObjectError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ونكنون_ينتيرفاك_خطأ": "sdbus.dbus_exceptions.DbusUnknownInterfaceError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ونيكس_بروسيس_يد_ونكنون_خطأ": "sdbus.dbus_exceptions.DbusUnixProcessIdUnknownError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ينتيراكتيف_اوثوريزاتيون_ريكويريد_خطأ": "sdbus.dbus_exceptions.DbusInteractiveAuthorizationRequiredError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ينفاليد_ارجس_خطأ": "sdbus.dbus_exceptions.DbusInvalidArgsError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ينفاليد_سيجناتور_خطأ": "sdbus.dbus_exceptions.DbusInvalidSignatureError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ينفاليد_ملف_كونتينت_خطأ": "sdbus.dbus_exceptions.DbusInvalidFileContentError",
    "سدبوس_دبوس_يكسيبتيونس_دبوس_ينكونسيستينت_ميساج_خطأ": "sdbus.dbus_exceptions.DbusInconsistentMessageError",
    "سدبوس_سد_بوس_ينتيرنالس_أضف_استثناء_مابينج": "sdbus.sd_bus_internals.add_exception_mapping",
    "سدبوس_سد_بوس_ينتيرنالس_ديكود_وبجيكت_مسار": "sdbus.sd_bus_internals.decode_object_path",
    "سدبوس_سد_بوس_ينتيرنالس_سد_بوس_افتح": "sdbus.sd_bus_internals.sd_bus_open",
    "سدبوس_سد_بوس_ينتيرنالس_سد_بوس_افتح_سيستيم": "sdbus.sd_bus_internals.sd_bus_open_system",
    "سدبوس_سد_بوس_ينتيرنالس_سد_بوس_افتح_سيستيم_ريموت": "sdbus.sd_bus_internals.sd_bus_open_system_remote",
    "سدبوس_سد_بوس_ينتيرنالس_سد_بوس_افتح_سيستيم_ماتشين": "sdbus.sd_bus_internals.sd_bus_open_system_machine",
    "سدبوس_سد_بوس_ينتيرنالس_سد_بوس_افتح_وسير": "sdbus.sd_bus_internals.sd_bus_open_user",
    "سدبوس_سد_بوس_ينتيرنالس_سد_بوس_افتح_وسير_ماتشين": "sdbus.sd_bus_internals.sd_bus_open_user_machine",
    "سدبوس_سد_بوس_ينتيرنالس_طبّق_استثناء_إلى_دبوس_خطأ": "sdbus.sd_bus_internals.map_exception_to_dbus_error",
    "سدبوس_سد_بوس_ينتيرنالس_هل_سيرفيك_اسم_فاليد": "sdbus.sd_bus_internals.is_service_name_valid",
    "سدبوس_سد_بوس_ينتيرنالس_هل_ميمبير_اسم_فاليد": "sdbus.sd_bus_internals.is_member_name_valid",
    "سدبوس_سد_بوس_ينتيرنالس_هل_وبجيكت_مسار_فاليد": "sdbus.sd_bus_internals.is_object_path_valid",
    "سدبوس_سد_بوس_ينتيرنالس_هل_ينتيرفاك_اسم_فاليد": "sdbus.sd_bus_internals.is_interface_name_valid",
    "سدبوس_سد_بوس_ينتيرنالس_ينكود_وبجيكت_مسار": "sdbus.sd_bus_internals.encode_object_path",
    "سدبوس_وتيلس_بارس_بارس_بروبيرتيس_تشانجيد": "sdbus.utils.parse.parse_properties_changed",
    "سدبوس_وتيلس_بارس_بارس_جلب_ماناجيد_وبجيكتس": "sdbus.utils.parse.parse_get_managed_objects",
    "سدبوس_وتيلس_بارس_بارس_ينتيرفاسيس_اديد": "sdbus.utils.parse.parse_interfaces_added",
    "سدبوس_وتيلس_بارس_بارس_ينتيرفاسيس_ريموفيد": "sdbus.utils.parse.parse_interfaces_removed",
    "سدبوس_وتيلس_ينسبيكت_ينسبيكت_دبوس_بوس": "sdbus.utils.inspect.inspect_dbus_bus",
    "سدبوس_وتيلس_ينسبيكت_ينسبيكت_دبوس_مسار": "sdbus.utils.inspect.inspect_dbus_path",
    "سدبوس_ونيتيست_دبوس_سيجنال_ريكوردير_أساس": "sdbus.unittest.DbusSignalRecorderBase",
    "سدبوس_ونيتيست_دبوس_سيجنال_ريكوردير_أساس_إيقاف": "sdbus.unittest.DbusSignalRecorderBase.stop",
    "سدبوس_ونيتيست_دبوس_سيجنال_ريكوردير_أساس_بدء": "sdbus.unittest.DbusSignalRecorderBase.start",
    "سدبوس_ونيتيست_دبوس_سيجنال_ريكوردير_ريموت": "sdbus.unittest.DbusSignalRecorderRemote",
    "سدبوس_ونيتيست_دبوس_سيجنال_ريكوردير_لوكال": "sdbus.unittest.DbusSignalRecorderLocal",
    "سدبوس_ونيتيست_يسولاتيد_دبوس_تيست_كاس": "sdbus.unittest.IsolatedDbusTestCase",
    "سدبوس_ونيتيست_يسولاتيد_دبوس_تيست_كاس_اسيرت_دبوس_سيجنال_يميتس": "sdbus.unittest.IsolatedDbusTestCase.assertDbusSignalEmits",
    "سدبوس_ونيتيست_يسولاتيد_دبوس_تيست_كاس_ضبط_وب": "sdbus.unittest.IsolatedDbusTestCase.setUp",
    "سدبوس_ينتيرفاك_جينيراتور_بارس_نص_منطقي": "sdbus.interface_generator.parse_str_bool",
    "سدبوس_ينتيرفاك_جينيراتور_جينيرات_بي_ملف": "sdbus.interface_generator.generate_py_file",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_ارجس_ينتروسبيكتيون": "sdbus.interface_generator.DbusArgsIntrospection",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_بروبيرتي_ينتروسبيكتيون": "sdbus.interface_generator.DbusPropertyIntrospection",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_سيج_إلى_تيبينج": "sdbus.interface_generator.DbusSigToTyping",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_سيج_إلى_تيبينج_تيبينج_باسيك": "sdbus.interface_generator.DbusSigToTyping.typing_basic",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_سيج_إلى_تيبينج_تيبينج_كومبليت": "sdbus.interface_generator.DbusSigToTyping.typing_complete",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_سيج_إلى_تيبينج_تيبينج_ينتو_صف": "sdbus.interface_generator.DbusSigToTyping.typing_into_tuple",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_سيج_إلى_تيبينج_سيج_إلى_تيبينج": "sdbus.interface_generator.DbusSigToTyping.sig_to_typing",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_سيج_إلى_تيبينج_شريحة_كونتينير": "sdbus.interface_generator.DbusSigToTyping.slice_container",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_سيج_إلى_تيبينج_قسّم_سيج": "sdbus.interface_generator.DbusSigToTyping.split_sig",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_سيج_إلى_تيبينج_نتيجة_تيبينج": "sdbus.interface_generator.DbusSigToTyping.result_typing",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_سيجنال_ينتروسبيكتيون": "sdbus.interface_generator.DbusSignalIntrospection",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_ميثود_ينروسبيكتيون": "sdbus.interface_generator.DbusMethodInrospection",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_ميمبير_مجرد": "sdbus.interface_generator.DbusMemberAbstract",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_ميمبير_مجرد_تكرار_سوب_يليمينتس": "sdbus.interface_generator.DbusMemberAbstract.iter_sub_elements",
    "سدبوس_ينتيرفاك_جينيراتور_دبوس_ينتيرفاك_ينتروسبيكتيون": "sdbus.interface_generator.DbusInterfaceIntrospection",
    "سدبوس_ينتيرفاك_جينيراتور_كاميل_كاس_إلى_سناك_كاس": "sdbus.interface_generator.camel_case_to_snake_case",
    "سدبوس_ينتيرفاك_جينيراتور_كسمل_إلى_ينتيرفاسيس_ينتروسبيكتيون": "sdbus.interface_generator.xml_to_interfaces_introspection",
    "سدبوس_ينتيرفاك_جينيراتور_ينتيرفاسيس_فروم_ملف": "sdbus.interface_generator.interfaces_from_file",
    "سدبوس_ينتيرفاك_جينيراتور_ينتيرفاسيس_فروم_نص": "sdbus.interface_generator.interfaces_from_str",
    "سدبوس_ينتيرفاك_جينيراتور_ينتيرفاك_اسم_إلى_كلاس": "sdbus.interface_generator.interface_name_to_class",
}

SDBUS_CONSTS = {
    "سدبوس_افتراضي_بوس_TYPE_تشيكينج": "sdbus.default_bus.TYPE_CHECKING",
    "سدبوس_دبوس_بروكسي_اسينك_بروبيرتي_TYPE_تشيكينج": "sdbus.dbus_proxy_async_property.TYPE_CHECKING",
    "سدبوس_دبوس_بروكسي_اسينك_سيجنال_TYPE_تشيكينج": "sdbus.dbus_proxy_async_signal.TYPE_CHECKING",
    "سدبوس_دبوس_بروكسي_اسينك_ميثود_TYPE_تشيكينج": "sdbus.dbus_proxy_async_method.TYPE_CHECKING",
    "سدبوس_دبوس_بروكسي_اسينك_وبجيكت_ماناجير_TYPE_تشيكينج": "sdbus.dbus_proxy_async_object_manager.TYPE_CHECKING",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاسيس_TYPE_تشيكينج": "sdbus.dbus_proxy_async_interfaces.TYPE_CHECKING",
    "سدبوس_دبوس_بروكسي_اسينك_ينتيرفاك_أساس_TYPE_تشيكينج": "sdbus.dbus_proxy_async_interface_base.TYPE_CHECKING",
    "سدبوس_دبوس_بروكسي_تزامن_بروبيرتي_TYPE_تشيكينج": "sdbus.dbus_proxy_sync_property.TYPE_CHECKING",
    "سدبوس_دبوس_بروكسي_تزامن_ميثود_TYPE_تشيكينج": "sdbus.dbus_proxy_sync_method.TYPE_CHECKING",
    "سدبوس_دبوس_بروكسي_تزامن_ينتيرفاسيس_TYPE_تشيكينج": "sdbus.dbus_proxy_sync_interfaces.TYPE_CHECKING",
    "سدبوس_دبوس_بروكسي_تزامن_ينتيرفاك_أساس_TYPE_تشيكينج": "sdbus.dbus_proxy_sync_interface_base.TYPE_CHECKING",
    "سدبوس_دبوس_كومون_فونكس_TYPE_تشيكينج": "sdbus.dbus_common_funcs.TYPE_CHECKING",
    "سدبوس_دبوس_كومون_فونكس_بروبيرتي_FLAGS_MASK": "sdbus.dbus_common_funcs.PROPERTY_FLAGS_MASK",
    "سدبوس_دبوس_كومون_يليمينتس_TYPE_تشيكينج": "sdbus.dbus_common_elements.TYPE_CHECKING",
    "سدبوس_دبوس_كومون_يليمينتس_ميمبير_NAME_ريكويريمينتس": "sdbus.dbus_common_elements.MEMBER_NAME_REQUIREMENTS",
    "سدبوس_دبوس_يكسيبتيونس_TYPE_تشيكينج": "sdbus.dbus_exceptions.TYPE_CHECKING",
    "سدبوس_وتيلس_بارس_TYPE_تشيكينج": "sdbus.utils.parse.TYPE_CHECKING",
    "سدبوس_وتيلس_ينسبيكت_TYPE_تشيكينج": "sdbus.utils.inspect.TYPE_CHECKING",
    "سدبوس_ونيتيست_TYPE_تشيكينج": "sdbus.unittest.TYPE_CHECKING",
    "سدبوس_ونيتيست_ديفنول": "sdbus.unittest.DEVNULL",
    "سدبوس_ونيتيست_سيجتيرم": "sdbus.unittest.SIGTERM",
    "سدبوس_ينتيرفاك_جينيراتور_TYPE_تشيكينج": "sdbus.interface_generator.TYPE_CHECKING",
}

IMPORT_MODULES = ['sdbus', 'sdbus.dbus_common_elements', 'sdbus.dbus_common_funcs', 'sdbus.dbus_exceptions', 'sdbus.dbus_proxy_async_interface_base', 'sdbus.dbus_proxy_async_interfaces', 'sdbus.dbus_proxy_async_method', 'sdbus.dbus_proxy_async_object_manager', 'sdbus.dbus_proxy_async_property', 'sdbus.dbus_proxy_async_signal', 'sdbus.dbus_proxy_sync_interface_base', 'sdbus.dbus_proxy_sync_interfaces', 'sdbus.dbus_proxy_sync_method', 'sdbus.dbus_proxy_sync_property', 'sdbus.default_bus', 'sdbus.interface_generator', 'sdbus.sd_bus_internals', 'sdbus.unittest', 'sdbus.utils.inspect', 'sdbus.utils.parse']
IMPORT_CHECK = r"(?<![\w.])(?:sdbus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SDBUS_HELP = [
    "# sdbus - مكتبة sdbus للغة APL",
]

_SDBUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sdbus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SDBUS_CONSTS:
        return SDBUS_CONSTS[word]
    if word in SDBUS_FUNCS:
        return SDBUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SDBUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SDBUS_TOKEN.sub(_sdbus_replace, text)
