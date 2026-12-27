"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_classSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassSerialized
    target = MainClassTarget()
    mothers = (ClassSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "classSerializationEvent",
        "event": "class serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class serialized event",
        "classDescription": "class contained all basic information/functinality of a class serialized event"
    }
