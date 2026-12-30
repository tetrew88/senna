"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskStateEvent
    target = ProgrammedTaskTarget()
    mothers = (ClassStateEvent, ProgrammedTaskEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "programmedTaskStateEvent",
        "event": "programmed task state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task state event",
        "classDescription": "class contained all basic information/functinality of a programmed task state event"
    }
