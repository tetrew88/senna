"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.notificationAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationAccessError
    target = NotificationTarget()
    mothers = (ClassAccessError, NotificationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "notificationAccessError",
        "event": "notification access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of notification access error",
        "classDescription": "class contained all basic information/functinality of all notification access error of the core"
    }
