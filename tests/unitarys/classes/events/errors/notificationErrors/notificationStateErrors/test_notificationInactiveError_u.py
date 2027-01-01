"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationInactiveError
    target = NotificationTarget()
    mothers = (NotificationStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "notificationStateError",
        "event": "notification inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of notification inactive error",
        "classDescription": "class contained all basic information/functinality of a notification inactive error"
    }
