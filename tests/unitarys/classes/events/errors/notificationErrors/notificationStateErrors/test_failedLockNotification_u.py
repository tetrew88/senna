"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedLockNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockNotification
    target = NotificationTarget()
    mothers = (NotificationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "notificationStateError",
        "event": "failed lock notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock notification error",
        "classDescription": "class contained all basic information/functinality of a failed lock notification error"
    }
