"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userSerializationEvents.userDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_userDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserDeserialized
    target = UserTarget()
    mothers = (UserSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userSerializationEvent",
        "event": "user deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user deserialized event",
        "classDescription": "class contained all basic information/functinality of a user deserialized event"
    }
