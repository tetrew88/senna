"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskStateChanged
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "programmedTaskStateEvent",
        "event": "programmed task state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task state changed event",
        "classDescription": "class contained all basic information/functinality of a programmed task state changed event"
    }
