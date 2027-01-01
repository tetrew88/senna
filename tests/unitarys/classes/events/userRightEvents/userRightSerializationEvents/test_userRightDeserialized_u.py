"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightSerializationEvents.userRightDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightDeserialized
    target = UserRightTarget()
    mothers = (UserRightSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userRightSerializationEvent",
        "event": "user right deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right deserialized event",
        "classDescription": "class contained all basic information/functinality of a user right deserialized event"
    }
