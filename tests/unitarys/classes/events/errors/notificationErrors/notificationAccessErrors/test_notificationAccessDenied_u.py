"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.notificationAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationAccessDenied
    target = NotificationTarget()
    mothers = (NotificationAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "notificationAccessError",
        "event": "notification access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of notification access denied error",
        "classDescription": "class contained all basic information/functinality of a notification access denied error"
    }
