"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationCreated
    target = NotificationTarget()
    mothers = (NotificationLifeCycleEvent,)
    defaultValues = {
        "eventType": "notificationLifeCycleEvent",
        "event": "notification created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification created event",
        "classDescription": "class contained all basic information/functinality of a notification created event"
    }
