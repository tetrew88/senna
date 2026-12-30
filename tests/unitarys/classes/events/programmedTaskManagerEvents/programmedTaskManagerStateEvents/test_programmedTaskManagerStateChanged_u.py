"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerStateChanged
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "programmedTaskManagerStateEvent",
        "event": "programmed task manager state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager state changed event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager state changed event"
    }
