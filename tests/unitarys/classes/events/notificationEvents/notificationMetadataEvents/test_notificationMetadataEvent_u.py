"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationMetadataEvents.notificationMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationMetadataEvent
    target = NotificationTarget()
    mothers = (ClassMetadataEvent, NotificationEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "notificationMetadataEvent",
        "event": "notification metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification metadata event",
        "classDescription": "class contained all basic information/functinality of a notification metadata event"
    }
