"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationStateEvent
    target = NotificationTarget()
    mothers = (ClassStateEvent, NotificationEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "notificationStateEvent",
        "event": "notification state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification state event",
        "classDescription": "class contained all basic information/functinality of a notification state event"
    }
