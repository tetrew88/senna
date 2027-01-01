"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationTagsErrors.notificationTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationTagsError
    target = NotificationTarget()
    mothers = (ClassTagsError, NotificationError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "notificationTagsError",
        "event": "notification tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of notification tags error",
        "classDescription": "class contained all basic information/functinality of all notification tags error of the core"
    }
