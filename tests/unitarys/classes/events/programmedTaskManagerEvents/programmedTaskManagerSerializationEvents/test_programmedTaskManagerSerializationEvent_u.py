"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerSerializationEvents.programmedTaskManagerSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerSerializationEvent
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassSerializationEvent, ProgrammedTaskManagerEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskManagerSerializationEvent",
        "event": "programmed task manager serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager serialization event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager serialization event"
    }
