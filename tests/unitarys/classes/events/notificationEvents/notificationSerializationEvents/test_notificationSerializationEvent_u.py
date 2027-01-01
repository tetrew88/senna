"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationSerializationEvents.notificationSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationSerializationEvent
    target = NotificationTarget()
    mothers = (ClassSerializationEvent, NotificationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "notificationSerializationEvent",
        "event": "notification serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification serialization event",
        "classDescription": "class contained all basic information/functinality of a notification serialization event"
    }
