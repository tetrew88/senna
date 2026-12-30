"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskSerializationEvents.programmedTaskSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskSerialized
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskSerializationEvent",
        "event": "programmed task serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task serialized event",
        "classDescription": "class contained all basic information/functinality of a programmed task serialized event"
    }
