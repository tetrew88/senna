"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationTimeToLiveUpdated
    target = NotificationTarget()
    mothers = (NotificationLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "notificationLifeCycleEvent",
        "event": "notification time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification time to live updated event",
        "classDescription": "class contained all basic information/functinality of a notification time to live updated event"
    }
