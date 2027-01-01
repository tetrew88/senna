"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationSerializationEvents.notificationSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationSerialized
    target = NotificationTarget()
    mothers = (NotificationSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "notificationSerializationEvent",
        "event": "notification serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification serialized event",
        "classDescription": "class contained all basic information/functinality of a notification serialized event"
    }
