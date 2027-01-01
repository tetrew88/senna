"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationPriorityError
    target = NotificationTarget()
    mothers = (NotificationStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "notificationStateError",
        "event": "notification priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of notification priority error",
        "classDescription": "class contained all basic information/functinality of a notification priority error"
    }
