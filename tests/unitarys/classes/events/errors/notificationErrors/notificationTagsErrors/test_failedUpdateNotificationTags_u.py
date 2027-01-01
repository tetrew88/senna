"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationTagsErrors.failedUpdateNotificationTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNotificationTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNotificationTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNotificationTags
    target = NotificationTarget()
    mothers = (NotificationTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "notificationTagsError",
        "event": "failed update notification tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update notification tags error",
        "classDescription": "class contained all basic information/functinality of a failed update notification tags error"
    }
