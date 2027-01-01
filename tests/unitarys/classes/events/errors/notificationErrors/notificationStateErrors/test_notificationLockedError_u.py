"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationLockedError
    target = NotificationTarget()
    mothers = (NotificationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "notificationStateError",
        "event": "notification locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of notification locked error",
        "classDescription": "class contained all basic information/functinality of a notification locked error"
    }
