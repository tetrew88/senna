"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedDisableNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableNotification
    target = NotificationTarget()
    mothers = (NotificationStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "notificationStateError",
        "event": "failed disable notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable notification error",
        "classDescription": "class contained all basic information/functinality of a failed disable notification error"
    }
