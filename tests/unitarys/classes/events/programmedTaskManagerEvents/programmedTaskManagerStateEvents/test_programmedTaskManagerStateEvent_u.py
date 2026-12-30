"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerStateEvent
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassStateEvent, ProgrammedTaskManagerEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "programmedTaskManagerStateEvent",
        "event": "programmed task manager state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager state event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager state event"
    }
