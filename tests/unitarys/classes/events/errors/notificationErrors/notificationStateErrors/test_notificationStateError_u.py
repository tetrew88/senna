"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationStateError
    target = NotificationTarget()
    mothers = (ClassStateError, NotificationError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "notificationStateError",
        "event": "notification state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification state error",
        "classDescription": "class contained all basic information/functinality of all notification state error of the core"
    }
