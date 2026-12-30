"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskDisabled
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskStateEvent",
        "event": "programmed task disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task disabled event",
        "classDescription": "class contained all basic information/functinality of a programmed task disabled event"
    }
