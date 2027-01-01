"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationUpdated
    target = NotificationTarget()
    mothers = (NotificationLifeCycleEvent,)
    defaultValues = {
        "eventType": "notificationLifeCycleEvent",
        "event": "notification updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification updated event",
        "classDescription": "class contained all basic information/functinality of a notification updated event"
    }
