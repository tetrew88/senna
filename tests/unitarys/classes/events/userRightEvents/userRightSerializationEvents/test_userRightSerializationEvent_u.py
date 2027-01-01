"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightSerializationEvents.userRightSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightSerializationEvent
    target = UserRightTarget()
    mothers = (ClassSerializationEvent, UserRightEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userRightSerializationEvent",
        "event": "user right serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right serialization event",
        "classDescription": "class contained all basic information/functinality of a user right serialization event"
    }
