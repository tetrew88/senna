"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerSerializationEvents.programmedTaskManagerDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerDeserialized
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskManagerSerializationEvent",
        "event": "programmed task manager deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager deserialized event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager deserialized event"
    }
