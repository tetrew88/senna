"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedChangeNotificationPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeNotificationPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeNotificationPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeNotificationPriority
    target = NotificationTarget()
    mothers = (NotificationStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "notificationStateError",
        "event": "failed change notification priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change notification priority error",
        "classDescription": "class contained all basic information/functinality of a failed change notification priority error"
    }
