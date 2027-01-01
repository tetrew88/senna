"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationExpired
    target = NotificationTarget()
    mothers = (NotificationLifeCycleEvent,)
    defaultValues = {
        "eventType": "notificationLifeCycleEvent",
        "event": "notification expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification expired event",
        "classDescription": "class contained all basic information/functinality of a notification expired event"
    }
