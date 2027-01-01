"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationActiveError
    target = NotificationTarget()
    mothers = (NotificationStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "notificationStateError",
        "event": "notification active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of notification active error",
        "classDescription": "class contained all basic information/functinality of a notification active error"
    }
