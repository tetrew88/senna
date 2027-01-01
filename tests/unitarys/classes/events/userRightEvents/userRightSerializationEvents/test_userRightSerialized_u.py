"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightSerializationEvents.userRightSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightSerialized
    target = UserRightTarget()
    mothers = (UserRightSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userRightSerializationEvent",
        "event": "user right serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right serialized event",
        "classDescription": "class contained all basic information/functinality of a user right serialized event"
    }
