"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerDisabled
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskManagerStateEvent",
        "event": "programmed task manager disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager disabled event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager disabled event"
    }
