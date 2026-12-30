"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskActivated
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskStateEvent",
        "event": "programmed task activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task activated event",
        "classDescription": "class contained all basic information/functinality of a programmed task activated event"
    }
