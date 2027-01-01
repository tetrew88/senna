"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedActivateNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateNotification
    target = NotificationTarget()
    mothers = (NotificationStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "notificationStateError",
        "event": "failed activate notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate notification error",
        "classDescription": "class contained all basic information/functinality of a failed activate notification error"
    }
