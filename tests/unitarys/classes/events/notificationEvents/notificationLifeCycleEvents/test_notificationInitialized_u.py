"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationInitialized
    target = NotificationTarget()
    mothers = (NotificationLifeCycleEvent,)
    defaultValues = {
        "eventType": "notificationLifeCycleEvent",
        "event": "notification initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification initialized event",
        "classDescription": "class contained all basic information/functinality of a notification initialized event"
    }
