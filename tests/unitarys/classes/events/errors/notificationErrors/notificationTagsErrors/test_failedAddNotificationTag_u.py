"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationTagsErrors.failedAddNotificationTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddNotificationTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddNotificationTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddNotificationTag
    target = NotificationTarget()
    mothers = (NotificationTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "notificationTagsError",
        "event": "failed add notification tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add notification tag error",
        "classDescription": "class contained all basic information/functinality of a failed add notification tag error"
    }
