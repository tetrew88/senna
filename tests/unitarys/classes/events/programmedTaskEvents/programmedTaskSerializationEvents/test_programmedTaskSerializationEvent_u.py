"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskSerializationEvents.programmedTaskSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskSerializationEvent
    target = ProgrammedTaskTarget()
    mothers = (ClassSerializationEvent, ProgrammedTaskEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskSerializationEvent",
        "event": "programmed task serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task serialization event",
        "classDescription": "class contained all basic information/functinality of a programmed task serialization event"
    }
