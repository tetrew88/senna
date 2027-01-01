"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationLifeCycleEvent
    target = NotificationTarget()
    mothers = (ClassLifeCycleEvent, NotificationEvent)
    defaultValues = {
        "eventType": "notificationLifeCycleEvent",
        "event": "notification life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification life cycle event",
        "classDescription": "class contained all basic information/functinality of a notification life cycle event"
    }
