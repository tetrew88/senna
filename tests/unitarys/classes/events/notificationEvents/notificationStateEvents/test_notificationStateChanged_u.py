"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationStateChanged
    target = NotificationTarget()
    mothers = (NotificationStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "notificationStateEvent",
        "event": "notification state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification state changed event",
        "classDescription": "class contained all basic information/functinality of a notification state changed event"
    }
