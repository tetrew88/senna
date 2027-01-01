"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationTagsEvents.notificationTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationTagsEvent
    target = NotificationTarget()
    mothers = (ClassTagsEvent, NotificationEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "notificationTagsEvent",
        "event": "notification tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification tags event",
        "classDescription": "class contained all basic information/functinality of a notification tags event"
    }
