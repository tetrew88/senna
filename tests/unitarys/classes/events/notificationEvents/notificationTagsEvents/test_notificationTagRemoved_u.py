"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationTagsEvents.notificationTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationTagRemoved
    target = NotificationTarget()
    mothers = (NotificationTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "notificationTagsEvent",
        "event": "notification tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification tag removed event",
        "classDescription": "class contained all basic information/functinality of a notification tag removed event"
    }
