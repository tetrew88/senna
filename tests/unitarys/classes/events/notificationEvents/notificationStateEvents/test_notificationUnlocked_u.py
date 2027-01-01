"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationUnlocked
    target = NotificationTarget()
    mothers = (NotificationStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "notificationStateEvent",
        "event": "notification unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification unlocked event",
        "classDescription": "class contained all basic information/functinality of a notification unlocked event"
    }
