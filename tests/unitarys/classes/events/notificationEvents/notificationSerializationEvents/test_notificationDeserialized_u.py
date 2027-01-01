"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationSerializationEvents.notificationDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationDeserialized
    target = NotificationTarget()
    mothers = (NotificationSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "notificationSerializationEvent",
        "event": "notification deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification deserialized event",
        "classDescription": "class contained all basic information/functinality of a notification deserialized event"
    }
