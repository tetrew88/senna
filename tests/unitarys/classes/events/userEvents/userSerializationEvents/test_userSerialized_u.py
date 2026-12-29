"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userSerializationEvents.userSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_userSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserSerialized
    target = UserTarget()
    mothers = (UserSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userSerializationEvent",
        "event": "user serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user serialized event",
        "classDescription": "class contained all basic information/functinality of a user serialized event"
    }
