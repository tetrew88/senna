"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationTagsEvents.notificationTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationTagAdded
    target = NotificationTarget()
    mothers = (NotificationTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "notificationTagsEvent",
        "event": "notification tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification tag added event",
        "classDescription": "class contained all basic information/functinality of a notification tag added event"
    }
