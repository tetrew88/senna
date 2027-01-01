"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationLocked
    target = NotificationTarget()
    mothers = (NotificationStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "notificationStateEvent",
        "event": "notification locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification locked event",
        "classDescription": "class contained all basic information/functinality of a notification locked event"
    }
