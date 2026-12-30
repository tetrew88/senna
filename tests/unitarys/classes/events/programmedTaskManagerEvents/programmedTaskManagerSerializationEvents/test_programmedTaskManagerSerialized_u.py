"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerSerializationEvents.programmedTaskManagerSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerSerialized
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskManagerSerializationEvent",
        "event": "programmed task manager serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager serialized event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager serialized event"
    }
