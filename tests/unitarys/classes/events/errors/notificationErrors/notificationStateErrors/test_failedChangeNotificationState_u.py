"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedChangeNotificationState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeNotificationState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeNotificationState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeNotificationState
    target = NotificationTarget()
    mothers = (NotificationStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "notificationStateError",
        "event": "failed change notification state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change notification state error",
        "classDescription": "class contained all basic information/functinality of a failed change notification state error"
    }
