"""مولّد تلقائياً — مكتبة cybrid_api_organization_python لـ APL.

مكتبة cybrid_api_organization للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cybrid_api_organization، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CYBRID_API_ORGANIZATION_PYTHON_FUNCS = {
    "سيبريد_ابي_ورجانيزاتيون_ابي_سوبسكريبتيون_ديليفيريس_ورجانيزاتيون_ابي_سوبسكريبتيون_ديليفيريس_ورجانيزاتيون_ابي": "cybrid_api_organization.api.subscription_deliveries_organization_api.SubscriptionDeliveriesOrganizationApi",
    "سيبريد_ابي_ورجانيزاتيون_ابي_سوبسكريبتيون_ديليفيريس_ورجانيزاتيون_ابي_سوبسكريبتيون_ديليفيريس_ورجانيزاتيون_ابي_إنشاء_سوبسكريبتيون_ديليفيري": "cybrid_api_organization.api.subscription_deliveries_organization_api.SubscriptionDeliveriesOrganizationApi.create_subscription_delivery",
    "سيبريد_ابي_ورجانيزاتيون_ابي_سوبسكريبتيون_ديليفيريس_ورجانيزاتيون_ابي_سوبسكريبتيون_ديليفيريس_ورجانيزاتيون_ابي_جلب_سوبسكريبتيون_ديليفيري": "cybrid_api_organization.api.subscription_deliveries_organization_api.SubscriptionDeliveriesOrganizationApi.get_subscription_delivery",
    "سيبريد_ابي_ورجانيزاتيون_ابي_سوبسكريبتيون_ديليفيريس_ورجانيزاتيون_ابي_سوبسكريبتيون_ديليفيريس_ورجانيزاتيون_ابي_قائمة_سوبسكريبتيون_ديليفيريس": "cybrid_api_organization.api.subscription_deliveries_organization_api.SubscriptionDeliveriesOrganizationApi.list_subscription_deliveries",
    "سيبريد_ابي_ورجانيزاتيون_ابي_سوبسكريبتيون_يفينتس_ورجانيزاتيون_ابي_سوبسكريبتيون_يفينتس_ورجانيزاتيون_ابي": "cybrid_api_organization.api.subscription_events_organization_api.SubscriptionEventsOrganizationApi",
    "سيبريد_ابي_ورجانيزاتيون_ابي_سوبسكريبتيون_يفينتس_ورجانيزاتيون_ابي_سوبسكريبتيون_يفينتس_ورجانيزاتيون_ابي_جلب_سوبسكريبتيون_يفينت": "cybrid_api_organization.api.subscription_events_organization_api.SubscriptionEventsOrganizationApi.get_subscription_event",
    "سيبريد_ابي_ورجانيزاتيون_ابي_سوبسكريبتيون_يفينتس_ورجانيزاتيون_ابي_سوبسكريبتيون_يفينتس_ورجانيزاتيون_ابي_قائمة_سوبسكريبتيون_يفينتس": "cybrid_api_organization.api.subscription_events_organization_api.SubscriptionEventsOrganizationApi.list_subscription_events",
    "سيبريد_ابي_ورجانيزاتيون_ابي_سوبسكريبتيونس_ورجانيزاتيون_ابي_سوبسكريبتيونس_ورجانيزاتيون_ابي": "cybrid_api_organization.api.subscriptions_organization_api.SubscriptionsOrganizationApi",
    "سيبريد_ابي_ورجانيزاتيون_ابي_سوبسكريبتيونس_ورجانيزاتيون_ابي_سوبسكريبتيونس_ورجانيزاتيون_ابي_إنشاء_سوبسكريبتيون": "cybrid_api_organization.api.subscriptions_organization_api.SubscriptionsOrganizationApi.create_subscription",
    "سيبريد_ابي_ورجانيزاتيون_ابي_سوبسكريبتيونس_ورجانيزاتيون_ابي_سوبسكريبتيونس_ورجانيزاتيون_ابي_احذف_سوبسكريبتيون": "cybrid_api_organization.api.subscriptions_organization_api.SubscriptionsOrganizationApi.delete_subscription",
    "سيبريد_ابي_ورجانيزاتيون_ابي_سوبسكريبتيونس_ورجانيزاتيون_ابي_سوبسكريبتيونس_ورجانيزاتيون_ابي_جلب_سوبسكريبتيون": "cybrid_api_organization.api.subscriptions_organization_api.SubscriptionsOrganizationApi.get_subscription",
    "سيبريد_ابي_ورجانيزاتيون_ابي_سوبسكريبتيونس_ورجانيزاتيون_ابي_سوبسكريبتيونس_ورجانيزاتيون_ابي_حدّث_سوبسكريبتيون": "cybrid_api_organization.api.subscriptions_organization_api.SubscriptionsOrganizationApi.update_subscription",
    "سيبريد_ابي_ورجانيزاتيون_ابي_سوبسكريبتيونس_ورجانيزاتيون_ابي_سوبسكريبتيونس_ورجانيزاتيون_ابي_قائمة_سوبسكريبتيونس": "cybrid_api_organization.api.subscriptions_organization_api.SubscriptionsOrganizationApi.list_subscriptions",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_ابي_كلينت": "cybrid_api_organization.api_client.ApiClient",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_ابي_كلينت_أغلق": "cybrid_api_organization.api_client.ApiClient.close",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_ابي_كلينت_استدعاء_ابي": "cybrid_api_organization.api_client.ApiClient.call_api",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_ابي_كلينت_باراميتيرس_إلى_توبليس": "cybrid_api_organization.api_client.ApiClient.parameters_to_tuples",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_ابي_كلينت_باراميتيرس_إلى_مولتيبارت": "cybrid_api_organization.api_client.ApiClient.parameters_to_multipart",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_ابي_كلينت_جلب_ملف_بيانات_اند_أغلق_ملف": "cybrid_api_organization.api_client.ApiClient.get_file_data_and_close_file",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_ابي_كلينت_حدّث_بارامس_فور_اوث": "cybrid_api_organization.api_client.ApiClient.update_params_for_auth",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_ابي_كلينت_ديسيرياليز": "cybrid_api_organization.api_client.ApiClient.deserialize",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_ابي_كلينت_ريكويست": "cybrid_api_organization.api_client.ApiClient.request",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_ابي_كلينت_سانيتيز_فور_سيرياليزاتيون": "cybrid_api_organization.api_client.ApiClient.sanitize_for_serialization",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_ابي_كلينت_سيليكت_هيدير_اكسيبت": "cybrid_api_organization.api_client.ApiClient.select_header_accept",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_ابي_كلينت_سيليكت_هيدير_كونتينت_نوع": "cybrid_api_organization.api_client.ApiClient.select_header_content_type",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_ابي_كلينت_ضبط_افتراضي_هيدير": "cybrid_api_organization.api_client.ApiClient.set_default_header",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_ابي_كلينت_فيليس_باراميتيرس": "cybrid_api_organization.api_client.ApiClient.files_parameters",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_يندبوينت": "cybrid_api_organization.api_client.Endpoint",
    "سيبريد_ابي_ورجانيزاتيون_ابي_كلينت_يندبوينت_استدعاء_ويث_هتب_معلومات": "cybrid_api_organization.api_client.Endpoint.call_with_http_info",
    "سيبريد_ابي_ورجانيزاتيون_ابي_ورجانيزاتيونس_ورجانيزاتيون_ابي_ورجانيزاتيونس_ورجانيزاتيون_ابي": "cybrid_api_organization.api.organizations_organization_api.OrganizationsOrganizationApi",
    "سيبريد_ابي_ورجانيزاتيون_ابي_ورجانيزاتيونس_ورجانيزاتيون_ابي_ورجانيزاتيونس_ورجانيزاتيون_ابي_جلب_ورجانيزاتيون": "cybrid_api_organization.api.organizations_organization_api.OrganizationsOrganizationApi.get_organization",
    "سيبريد_ابي_ورجانيزاتيون_ابي_ورجانيزاتيونس_ورجانيزاتيون_ابي_ورجانيزاتيونس_ورجانيزاتيون_ابي_حدّث_ورجانيزاتيون": "cybrid_api_organization.api.organizations_organization_api.OrganizationsOrganizationApi.update_organization",
    "سيبريد_ابي_ورجانيزاتيون_ريست_REST_ريسبونس": "cybrid_api_organization.rest.RESTResponse",
    "سيبريد_ابي_ورجانيزاتيون_ريست_REST_ريسبونس_جيثيدير": "cybrid_api_organization.rest.RESTResponse.getheader",
    "سيبريد_ابي_ورجانيزاتيون_ريست_REST_ريسبونس_جيثيديرس": "cybrid_api_organization.rest.RESTResponse.getheaders",
    "سيبريد_ابي_ورجانيزاتيون_ريست_REST_كلينت_وبجيكت": "cybrid_api_organization.rest.RESTClientObject",
    "سيبريد_ابي_ورجانيزاتيون_ريست_REST_كلينت_وبجيكت_GET": "cybrid_api_organization.rest.RESTClientObject.GET",
    "سيبريد_ابي_ورجانيزاتيون_ريست_REST_كلينت_وبجيكت_HEAD": "cybrid_api_organization.rest.RESTClientObject.HEAD",
    "سيبريد_ابي_ورجانيزاتيون_ريست_REST_كلينت_وبجيكت_PATCH": "cybrid_api_organization.rest.RESTClientObject.PATCH",
    "سيبريد_ابي_ورجانيزاتيون_ريست_REST_كلينت_وبجيكت_POST": "cybrid_api_organization.rest.RESTClientObject.POST",
    "سيبريد_ابي_ورجانيزاتيون_ريست_REST_كلينت_وبجيكت_PUT": "cybrid_api_organization.rest.RESTClientObject.PUT",
    "سيبريد_ابي_ورجانيزاتيون_ريست_REST_كلينت_وبجيكت_احذف": "cybrid_api_organization.rest.RESTClientObject.DELETE",
    "سيبريد_ابي_ورجانيزاتيون_ريست_REST_كلينت_وبجيكت_خيارات": "cybrid_api_organization.rest.RESTClientObject.OPTIONS",
    "سيبريد_ابي_ورجانيزاتيون_ريست_REST_كلينت_وبجيكت_ريكويست": "cybrid_api_organization.rest.RESTClientObject.request",
    "سيبريد_ابي_ورجانيزاتيون_ريست_شاولد_بيباس_بروكسيس": "cybrid_api_organization.rest.should_bypass_proxies",
    "سيبريد_ابي_ورجانيزاتيون_ريست_هل_يبف_4": "cybrid_api_organization.rest.is_ipv4",
    "سيبريد_ابي_ورجانيزاتيون_ريست_ين_يبف_4_نيت": "cybrid_api_organization.rest.in_ipv4net",
    "سيبريد_ابي_ورجانيزاتيون_كونفيجوراتيون_كونفيجوراتيون": "cybrid_api_organization.configuration.Configuration",
    "سيبريد_ابي_ورجانيزاتيون_كونفيجوراتيون_كونفيجوراتيون_إلى_ديبوج_ريبورت": "cybrid_api_organization.configuration.Configuration.to_debug_report",
    "سيبريد_ابي_ورجانيزاتيون_كونفيجوراتيون_كونفيجوراتيون_اوث_سيتينجس": "cybrid_api_organization.configuration.Configuration.auth_settings",
    "سيبريد_ابي_ورجانيزاتيون_كونفيجوراتيون_كونفيجوراتيون_جلب_ابي_مفتاح_ويث_بريفيكس": "cybrid_api_organization.configuration.Configuration.get_api_key_with_prefix",
    "سيبريد_ابي_ورجانيزاتيون_كونفيجوراتيون_كونفيجوراتيون_جلب_افتراضي_انسخ": "cybrid_api_organization.configuration.Configuration.get_default_copy",
    "سيبريد_ابي_ورجانيزاتيون_كونفيجوراتيون_كونفيجوراتيون_جلب_باسيك_اوث_توكين": "cybrid_api_organization.configuration.Configuration.get_basic_auth_token",
    "سيبريد_ابي_ورجانيزاتيون_كونفيجوراتيون_كونفيجوراتيون_جلب_هوست_سيتينجس": "cybrid_api_organization.configuration.Configuration.get_host_settings",
    "سيبريد_ابي_ورجانيزاتيون_كونفيجوراتيون_كونفيجوراتيون_جلب_هوست_فروم_سيتينجس": "cybrid_api_organization.configuration.Configuration.get_host_from_settings",
    "سيبريد_ابي_ورجانيزاتيون_كونفيجوراتيون_كونفيجوراتيون_ضبط_افتراضي": "cybrid_api_organization.configuration.Configuration.set_default",
    "سيبريد_ابي_ورجانيزاتيون_موديل_باتش_سوبسكريبتيون_باتش_سوبسكريبتيون": "cybrid_api_organization.model.patch_subscription.PatchSubscription",
    "سيبريد_ابي_ورجانيزاتيون_موديل_باتش_سوبسكريبتيون_باتش_سوبسكريبتيون_اديتيونال_بروبيرتيس_نوع": "cybrid_api_organization.model.patch_subscription.PatchSubscription.additional_properties_type",
    "سيبريد_ابي_ورجانيزاتيون_موديل_باتش_سوبسكريبتيون_باتش_سوبسكريبتيون_ديسكريميناتور": "cybrid_api_organization.model.patch_subscription.PatchSubscription.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_باتش_سوبسكريبتيون_باتش_سوبسكريبتيون_وبينابي_أنواع": "cybrid_api_organization.model.patch_subscription.PatchSubscription.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_باتش_ورجانيزاتيون_باتش_ورجانيزاتيون": "cybrid_api_organization.model.patch_organization.PatchOrganization",
    "سيبريد_ابي_ورجانيزاتيون_موديل_باتش_ورجانيزاتيون_باتش_ورجانيزاتيون_اديتيونال_بروبيرتيس_نوع": "cybrid_api_organization.model.patch_organization.PatchOrganization.additional_properties_type",
    "سيبريد_ابي_ورجانيزاتيون_موديل_باتش_ورجانيزاتيون_باتش_ورجانيزاتيون_ديسكريميناتور": "cybrid_api_organization.model.patch_organization.PatchOrganization.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_باتش_ورجانيزاتيون_باتش_ورجانيزاتيون_وبينابي_أنواع": "cybrid_api_organization.model.patch_organization.PatchOrganization.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_بوست_سوبسكريبتيون_بوست_سوبسكريبتيون": "cybrid_api_organization.model.post_subscription.PostSubscription",
    "سيبريد_ابي_ورجانيزاتيون_موديل_بوست_سوبسكريبتيون_بوست_سوبسكريبتيون_اديتيونال_بروبيرتيس_نوع": "cybrid_api_organization.model.post_subscription.PostSubscription.additional_properties_type",
    "سيبريد_ابي_ورجانيزاتيون_موديل_بوست_سوبسكريبتيون_بوست_سوبسكريبتيون_ديسكريميناتور": "cybrid_api_organization.model.post_subscription.PostSubscription.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_بوست_سوبسكريبتيون_بوست_سوبسكريبتيون_وبينابي_أنواع": "cybrid_api_organization.model.post_subscription.PostSubscription.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_بوست_سوبسكريبتيون_ديليفيري_بوست_سوبسكريبتيون_ديليفيري": "cybrid_api_organization.model.post_subscription_delivery.PostSubscriptionDelivery",
    "سيبريد_ابي_ورجانيزاتيون_موديل_بوست_سوبسكريبتيون_ديليفيري_بوست_سوبسكريبتيون_ديليفيري_اديتيونال_بروبيرتيس_نوع": "cybrid_api_organization.model.post_subscription_delivery.PostSubscriptionDelivery.additional_properties_type",
    "سيبريد_ابي_ورجانيزاتيون_موديل_بوست_سوبسكريبتيون_ديليفيري_بوست_سوبسكريبتيون_ديليفيري_ديسكريميناتور": "cybrid_api_organization.model.post_subscription_delivery.PostSubscriptionDelivery.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_بوست_سوبسكريبتيون_ديليفيري_بوست_سوبسكريبتيون_ديليفيري_وبينابي_أنواع": "cybrid_api_organization.model.post_subscription_delivery.PostSubscriptionDelivery.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_خطأ_ريسبونس_خطأ_ريسبونس": "cybrid_api_organization.model.error_response.ErrorResponse",
    "سيبريد_ابي_ورجانيزاتيون_موديل_خطأ_ريسبونس_خطأ_ريسبونس_اديتيونال_بروبيرتيس_نوع": "cybrid_api_organization.model.error_response.ErrorResponse.additional_properties_type",
    "سيبريد_ابي_ورجانيزاتيون_موديل_خطأ_ريسبونس_خطأ_ريسبونس_ديسكريميناتور": "cybrid_api_organization.model.error_response.ErrorResponse.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_خطأ_ريسبونس_خطأ_ريسبونس_وبينابي_أنواع": "cybrid_api_organization.model.error_response.ErrorResponse.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_حالة_سوبسكريبتيون_حالة": "cybrid_api_organization.model.subscription_state.SubscriptionState",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_حالة_سوبسكريبتيون_حالة_ديسكريميناتور": "cybrid_api_organization.model.subscription_state.SubscriptionState.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_حالة_سوبسكريبتيون_حالة_وبينابي_أنواع": "cybrid_api_organization.model.subscription_state.SubscriptionState.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_ديليفيري_سوبسكريبتيون_ديليفيري": "cybrid_api_organization.model.subscription_delivery.SubscriptionDelivery",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_ديليفيري_سوبسكريبتيون_ديليفيري_اديتيونال_بروبيرتيس_نوع": "cybrid_api_organization.model.subscription_delivery.SubscriptionDelivery.additional_properties_type",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_ديليفيري_سوبسكريبتيون_ديليفيري_ديسكريميناتور": "cybrid_api_organization.model.subscription_delivery.SubscriptionDelivery.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_ديليفيري_سوبسكريبتيون_ديليفيري_وبينابي_أنواع": "cybrid_api_organization.model.subscription_delivery.SubscriptionDelivery.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_ديليفيري_قائمة_سوبسكريبتيون_ديليفيري_قائمة": "cybrid_api_organization.model.subscription_delivery_list.SubscriptionDeliveryList",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_ديليفيري_قائمة_سوبسكريبتيون_ديليفيري_قائمة_اديتيونال_بروبيرتيس_نوع": "cybrid_api_organization.model.subscription_delivery_list.SubscriptionDeliveryList.additional_properties_type",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_ديليفيري_قائمة_سوبسكريبتيون_ديليفيري_قائمة_ديسكريميناتور": "cybrid_api_organization.model.subscription_delivery_list.SubscriptionDeliveryList.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_ديليفيري_قائمة_سوبسكريبتيون_ديليفيري_قائمة_وبينابي_أنواع": "cybrid_api_organization.model.subscription_delivery_list.SubscriptionDeliveryList.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_ديليفيري_قائمة_كسول_يمبورت": "cybrid_api_organization.model.subscription_delivery_list.lazy_import",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_سوبسكريبتيون": "cybrid_api_organization.model.subscription.Subscription",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_سوبسكريبتيون_اديتيونال_بروبيرتيس_نوع": "cybrid_api_organization.model.subscription.Subscription.additional_properties_type",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_سوبسكريبتيون_ديسكريميناتور": "cybrid_api_organization.model.subscription.Subscription.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_سوبسكريبتيون_وبينابي_أنواع": "cybrid_api_organization.model.subscription.Subscription.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_قائمة_سوبسكريبتيون_قائمة": "cybrid_api_organization.model.subscription_list.SubscriptionList",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_قائمة_سوبسكريبتيون_قائمة_اديتيونال_بروبيرتيس_نوع": "cybrid_api_organization.model.subscription_list.SubscriptionList.additional_properties_type",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_قائمة_سوبسكريبتيون_قائمة_ديسكريميناتور": "cybrid_api_organization.model.subscription_list.SubscriptionList.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_قائمة_سوبسكريبتيون_قائمة_وبينابي_أنواع": "cybrid_api_organization.model.subscription_list.SubscriptionList.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_قائمة_كسول_يمبورت": "cybrid_api_organization.model.subscription_list.lazy_import",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_نوع_سوبسكريبتيون_نوع": "cybrid_api_organization.model.subscription_type.SubscriptionType",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_نوع_سوبسكريبتيون_نوع_ديسكريميناتور": "cybrid_api_organization.model.subscription_type.SubscriptionType.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_نوع_سوبسكريبتيون_نوع_وبينابي_أنواع": "cybrid_api_organization.model.subscription_type.SubscriptionType.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_يفينت_سوبسكريبتيون_يفينت": "cybrid_api_organization.model.subscription_event.SubscriptionEvent",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_يفينت_سوبسكريبتيون_يفينت_اديتيونال_بروبيرتيس_نوع": "cybrid_api_organization.model.subscription_event.SubscriptionEvent.additional_properties_type",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_يفينت_سوبسكريبتيون_يفينت_ديسكريميناتور": "cybrid_api_organization.model.subscription_event.SubscriptionEvent.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_يفينت_سوبسكريبتيون_يفينت_وبينابي_أنواع": "cybrid_api_organization.model.subscription_event.SubscriptionEvent.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_يفينت_قائمة_سوبسكريبتيون_يفينت_قائمة": "cybrid_api_organization.model.subscription_event_list.SubscriptionEventList",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_يفينت_قائمة_سوبسكريبتيون_يفينت_قائمة_اديتيونال_بروبيرتيس_نوع": "cybrid_api_organization.model.subscription_event_list.SubscriptionEventList.additional_properties_type",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_يفينت_قائمة_سوبسكريبتيون_يفينت_قائمة_ديسكريميناتور": "cybrid_api_organization.model.subscription_event_list.SubscriptionEventList.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_يفينت_قائمة_سوبسكريبتيون_يفينت_قائمة_وبينابي_أنواع": "cybrid_api_organization.model.subscription_event_list.SubscriptionEventList.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_يفينت_قائمة_كسول_يمبورت": "cybrid_api_organization.model.subscription_event_list.lazy_import",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_ينفيرونمينت_سوبسكريبتيون_ينفيرونمينت": "cybrid_api_organization.model.subscription_environment.SubscriptionEnvironment",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_ينفيرونمينت_سوبسكريبتيون_ينفيرونمينت_ديسكريميناتور": "cybrid_api_organization.model.subscription_environment.SubscriptionEnvironment.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_سوبسكريبتيون_ينفيرونمينت_سوبسكريبتيون_ينفيرونمينت_وبينابي_أنواع": "cybrid_api_organization.model.subscription_environment.SubscriptionEnvironment.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_قائمة_ريكويست_باج_قائمة_ريكويست_باج": "cybrid_api_organization.model.list_request_page.ListRequestPage",
    "سيبريد_ابي_ورجانيزاتيون_موديل_قائمة_ريكويست_باج_قائمة_ريكويست_باج_ديسكريميناتور": "cybrid_api_organization.model.list_request_page.ListRequestPage.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_قائمة_ريكويست_باج_قائمة_ريكويست_باج_وبينابي_أنواع": "cybrid_api_organization.model.list_request_page.ListRequestPage.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_قائمة_ريكويست_بير_باج_قائمة_ريكويست_بير_باج": "cybrid_api_organization.model.list_request_per_page.ListRequestPerPage",
    "سيبريد_ابي_ورجانيزاتيون_موديل_قائمة_ريكويست_بير_باج_قائمة_ريكويست_بير_باج_ديسكريميناتور": "cybrid_api_organization.model.list_request_per_page.ListRequestPerPage.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_قائمة_ريكويست_بير_باج_قائمة_ريكويست_بير_باج_وبينابي_أنواع": "cybrid_api_organization.model.list_request_per_page.ListRequestPerPage.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_احذف_ونكويرسيبل": "cybrid_api_organization.model_utils.remove_uncoercible",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_افتح_ابي_موديل": "cybrid_api_organization.model_utils.OpenApiModel",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_افتح_ابي_موديل_ضبط_اتريبوت": "cybrid_api_organization.model_utils.OpenApiModel.set_attribute",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_الوس_سينجل_قيمة_ينبوت": "cybrid_api_organization.model_utils.allows_single_value_input",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_تشانج_مفاتيح_جس_إلى_بيثون": "cybrid_api_organization.model_utils.change_keys_js_to_python",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_تشيك_الويد_قيم": "cybrid_api_organization.model_utils.check_allowed_values",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_تشيك_فاليداتيونس": "cybrid_api_organization.model_utils.check_validations",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_جلب_الوف_ينستانسيس": "cybrid_api_organization.model_utils.get_allof_instances",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_جلب_انيوف_ينستانسيس": "cybrid_api_organization.model_utils.get_anyof_instances",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_جلب_بوسيبل_كلاسيس": "cybrid_api_organization.model_utils.get_possible_classes",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_جلب_ديسكارديد_ارجس": "cybrid_api_organization.model_utils.get_discarded_args",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_جلب_ديسكريميناتور_كلاس": "cybrid_api_organization.model_utils.get_discriminator_class",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_جلب_ديسكريميناتيد_كلاسيس": "cybrid_api_organization.model_utils.get_discriminated_classes",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_جلب_ريكويريد_نوع_كلاسيس": "cybrid_api_organization.model_utils.get_required_type_classes",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_جلب_سيمبل_كلاس": "cybrid_api_organization.model_utils.get_simple_class",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_جلب_فاليد_كلاسيس_فراس": "cybrid_api_organization.model_utils.get_valid_classes_phrase",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_جلب_نوع_خطأ": "cybrid_api_organization.model_utils.get_type_error",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_جلب_ونيوف_ينستانك": "cybrid_api_organization.model_utils.get_oneof_instance",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_ديسيرياليز_بريميتيف": "cybrid_api_organization.model_utils.deserialize_primitive",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_ديسيرياليز_ملف": "cybrid_api_organization.model_utils.deserialize_file",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_ديسيرياليز_موديل": "cybrid_api_organization.model_utils.deserialize_model",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_فاليدات_اند_كونفيرت_أنواع": "cybrid_api_organization.model_utils.validate_and_convert_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_فاليدات_جلب_كومبوسيد_معلومات": "cybrid_api_organization.model_utils.validate_get_composed_info",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_كومبوسيد_موديل_ينبوت_كلاسيس": "cybrid_api_organization.model_utils.composed_model_input_classes",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_كونفيرت_جس_ارجس_إلى_بيثون_ارجس": "cybrid_api_organization.model_utils.convert_js_args_to_python_args",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_محاولة_كونفيرت_عنصر": "cybrid_api_organization.model_utils.attempt_convert_item",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_مخزّن_بروبيرتي": "cybrid_api_organization.model_utils.cached_property",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_موديل_إلى_قاموس": "cybrid_api_organization.model_utils.model_to_dict",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_موديل_سيمبل": "cybrid_api_organization.model_utils.ModelSimple",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_موديل_سيمبل_إلى_نص": "cybrid_api_organization.model_utils.ModelSimple.to_str",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_موديل_سيمبل_جلب": "cybrid_api_organization.model_utils.ModelSimple.get",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_موديل_كومبوسيد": "cybrid_api_organization.model_utils.ModelComposed",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_موديل_كومبوسيد_إلى_قاموس": "cybrid_api_organization.model_utils.ModelComposed.to_dict",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_موديل_كومبوسيد_إلى_نص": "cybrid_api_organization.model_utils.ModelComposed.to_str",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_موديل_كومبوسيد_جلب": "cybrid_api_organization.model_utils.ModelComposed.get",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_موديل_نورمال": "cybrid_api_organization.model_utils.ModelNormal",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_موديل_نورمال_إلى_قاموس": "cybrid_api_organization.model_utils.ModelNormal.to_dict",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_موديل_نورمال_إلى_نص": "cybrid_api_organization.model_utils.ModelNormal.to_str",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_موديل_نورمال_جلب": "cybrid_api_organization.model_utils.ModelNormal.get",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_نوع_خطأ_ميساج": "cybrid_api_organization.model_utils.type_error_message",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_هل_جسون_فاليداتيون_ينابليد": "cybrid_api_organization.model_utils.is_json_validation_enabled",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_هل_فاليد_نوع": "cybrid_api_organization.model_utils.is_valid_type",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_هل_نوع_نولابل": "cybrid_api_organization.model_utils.is_type_nullable",
    "سيبريد_ابي_ورجانيزاتيون_موديل_وتيلس_وردير_ريسبونس_أنواع": "cybrid_api_organization.model_utils.order_response_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_ورجانيزاتيون_قائمة_كسول_يمبورت": "cybrid_api_organization.model.organization_list.lazy_import",
    "سيبريد_ابي_ورجانيزاتيون_موديل_ورجانيزاتيون_قائمة_ورجانيزاتيون_قائمة": "cybrid_api_organization.model.organization_list.OrganizationList",
    "سيبريد_ابي_ورجانيزاتيون_موديل_ورجانيزاتيون_قائمة_ورجانيزاتيون_قائمة_اديتيونال_بروبيرتيس_نوع": "cybrid_api_organization.model.organization_list.OrganizationList.additional_properties_type",
    "سيبريد_ابي_ورجانيزاتيون_موديل_ورجانيزاتيون_قائمة_ورجانيزاتيون_قائمة_ديسكريميناتور": "cybrid_api_organization.model.organization_list.OrganizationList.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_ورجانيزاتيون_قائمة_ورجانيزاتيون_قائمة_وبينابي_أنواع": "cybrid_api_organization.model.organization_list.OrganizationList.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_موديل_ورجانيزاتيون_ورجانيزاتيون": "cybrid_api_organization.model.organization.Organization",
    "سيبريد_ابي_ورجانيزاتيون_موديل_ورجانيزاتيون_ورجانيزاتيون_اديتيونال_بروبيرتيس_نوع": "cybrid_api_organization.model.organization.Organization.additional_properties_type",
    "سيبريد_ابي_ورجانيزاتيون_موديل_ورجانيزاتيون_ورجانيزاتيون_ديسكريميناتور": "cybrid_api_organization.model.organization.Organization.discriminator",
    "سيبريد_ابي_ورجانيزاتيون_موديل_ورجانيزاتيون_ورجانيزاتيون_وبينابي_أنواع": "cybrid_api_organization.model.organization.Organization.openapi_types",
    "سيبريد_ابي_ورجانيزاتيون_يكسيبتيونس_ابي_اتريبوت_خطأ": "cybrid_api_organization.exceptions.ApiAttributeError",
    "سيبريد_ابي_ورجانيزاتيون_يكسيبتيونس_ابي_استثناء": "cybrid_api_organization.exceptions.ApiException",
    "سيبريد_ابي_ورجانيزاتيون_يكسيبتيونس_ابي_قيمة_خطأ": "cybrid_api_organization.exceptions.ApiValueError",
    "سيبريد_ابي_ورجانيزاتيون_يكسيبتيونس_ابي_مفتاح_خطأ": "cybrid_api_organization.exceptions.ApiKeyError",
    "سيبريد_ابي_ورجانيزاتيون_يكسيبتيونس_ابي_نوع_خطأ": "cybrid_api_organization.exceptions.ApiTypeError",
    "سيبريد_ابي_ورجانيزاتيون_يكسيبتيونس_افتح_ابي_استثناء": "cybrid_api_organization.exceptions.OpenApiException",
    "سيبريد_ابي_ورجانيزاتيون_يكسيبتيونس_ريندير_مسار": "cybrid_api_organization.exceptions.render_path",
    "سيبريد_ابي_ورجانيزاتيون_يكسيبتيونس_سيرفيك_استثناء": "cybrid_api_organization.exceptions.ServiceException",
    "سيبريد_ابي_ورجانيزاتيون_يكسيبتيونس_فوربيدين_استثناء": "cybrid_api_organization.exceptions.ForbiddenException",
    "سيبريد_ابي_ورجانيزاتيون_يكسيبتيونس_نوت_فاوند_استثناء": "cybrid_api_organization.exceptions.NotFoundException",
    "سيبريد_ابي_ورجانيزاتيون_يكسيبتيونس_وناوثوريزيد_استثناء": "cybrid_api_organization.exceptions.UnauthorizedException",
}

CYBRID_API_ORGANIZATION_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['cybrid_api_organization', 'cybrid_api_organization.api.organizations_organization_api', 'cybrid_api_organization.api.subscription_deliveries_organization_api', 'cybrid_api_organization.api.subscription_events_organization_api', 'cybrid_api_organization.api.subscriptions_organization_api', 'cybrid_api_organization.api_client', 'cybrid_api_organization.configuration', 'cybrid_api_organization.exceptions', 'cybrid_api_organization.model.error_response', 'cybrid_api_organization.model.list_request_page', 'cybrid_api_organization.model.list_request_per_page', 'cybrid_api_organization.model.organization', 'cybrid_api_organization.model.organization_list', 'cybrid_api_organization.model.patch_organization', 'cybrid_api_organization.model.patch_subscription', 'cybrid_api_organization.model.post_subscription', 'cybrid_api_organization.model.post_subscription_delivery', 'cybrid_api_organization.model.subscription', 'cybrid_api_organization.model.subscription_delivery', 'cybrid_api_organization.model.subscription_delivery_list', 'cybrid_api_organization.model.subscription_environment', 'cybrid_api_organization.model.subscription_event', 'cybrid_api_organization.model.subscription_event_list', 'cybrid_api_organization.model.subscription_list', 'cybrid_api_organization.model.subscription_state', 'cybrid_api_organization.model.subscription_type', 'cybrid_api_organization.model_utils', 'cybrid_api_organization.rest']
IMPORT_CHECK = r"(?<![\w.])(?:cybrid_api_organization)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CYBRID_API_ORGANIZATION_PYTHON_HELP = [
    "# cybrid_api_organization_python - مكتبة cybrid_api_organization للغة APL",
]

_CYBRID_API_ORGANIZATION_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cybrid_api_organization_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CYBRID_API_ORGANIZATION_PYTHON_CONSTS:
        return CYBRID_API_ORGANIZATION_PYTHON_CONSTS[word]
    if word in CYBRID_API_ORGANIZATION_PYTHON_FUNCS:
        return CYBRID_API_ORGANIZATION_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CYBRID_API_ORGANIZATION_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CYBRID_API_ORGANIZATION_PYTHON_TOKEN.sub(_cybrid_api_organization_python_replace, text)
