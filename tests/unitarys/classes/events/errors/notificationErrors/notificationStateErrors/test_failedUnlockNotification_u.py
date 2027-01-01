"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedUnlockNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockNotification
    target = NotificationTarget()
    mothers = (NotificationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "notificationStateError",
        "event": "failed unlock notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock notification error",
        "classDescription": "class contained all basic information/functinality of a failed unlock notification error"
    }
