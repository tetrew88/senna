"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationEvent
    target = NotificationTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "notificationEvent",
        "event": "notification event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification event",
        "classDescription": "class contained all basic information/functinality of all notification event of the core"
    }
