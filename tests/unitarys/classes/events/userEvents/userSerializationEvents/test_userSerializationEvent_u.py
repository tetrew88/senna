"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userSerializationEvents.userSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserSerializationEvent
    target = UserTarget()
    mothers = (ClassSerializationEvent, UserEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userSerializationEvent",
        "event": "user serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user serialization event",
        "classDescription": "class contained all basic information/functinality of a user serialization event"
    }
