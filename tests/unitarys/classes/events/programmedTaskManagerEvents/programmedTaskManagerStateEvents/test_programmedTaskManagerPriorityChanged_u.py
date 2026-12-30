"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerPriorityChanged
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "programmedTaskManagerStateEvent",
        "event": "programmed task manager priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager priority changed event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager priority changed event"
    }
