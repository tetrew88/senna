"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerActivated
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskManagerStateEvent",
        "event": "programmed task manager activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager activated event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager activated event"
    }
