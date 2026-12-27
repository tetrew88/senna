"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_classSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassSerializationEvent
    target = MainClassTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "classSerializationEvent",
        "event": "class serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class serialization event",
        "classDescription": "class contained all basic information/functinality of a class serialization event"
    }
