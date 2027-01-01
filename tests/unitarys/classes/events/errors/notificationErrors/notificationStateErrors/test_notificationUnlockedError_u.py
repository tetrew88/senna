"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationUnlockedError
    target = NotificationTarget()
    mothers = (NotificationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "notificationStateError",
        "event": "notification unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of notification unlocked error",
        "classDescription": "class contained all basic information/functinality of a notification unlocked error"
    }
