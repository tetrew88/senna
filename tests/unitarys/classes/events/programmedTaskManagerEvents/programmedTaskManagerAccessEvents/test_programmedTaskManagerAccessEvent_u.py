"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerAccessEvents.programmedTaskManagerAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerAccessEvent
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassAccessEvent, ProgrammedTaskManagerEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "programmedTaskManagerAccessEvent",
        "event": "programmed task manager access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager access event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager access event"
    }
