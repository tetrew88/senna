"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskSerializationEvents.programmedTaskDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskDeserialized
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskSerializationEvent",
        "event": "programmed task deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task deserialized event",
        "classDescription": "class contained all basic information/functinality of a programmed task deserialized event"
    }
