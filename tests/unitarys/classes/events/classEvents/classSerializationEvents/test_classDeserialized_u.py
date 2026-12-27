"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_classDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassDeserialized
    target = MainClassTarget()
    mothers = (ClassSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "classSerializationEvent",
        "event": "class deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class deserialized event",
        "classDescription": "class contained all basic information/functinality of a class deserialized event"
    }
