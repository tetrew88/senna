"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationOperationEvents.notificationOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationOperationEvent
    target = NotificationTarget()
    mothers = (NotificationEvent,)
    defaultValues = {
        "notificationOperation": "",
        "eventType": "notificationOperationEvent",
        "event": "notification operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification operation event",
        "classDescription": "class contained all basic information/functinality of all notification operation event of the core"
    }
