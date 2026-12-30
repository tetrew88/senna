"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskPriorityChanged
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "programmedTaskStateEvent",
        "event": "programmed task priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task priority changed event",
        "classDescription": "class contained all basic information/functinality of a programmed task priority changed event"
    }
