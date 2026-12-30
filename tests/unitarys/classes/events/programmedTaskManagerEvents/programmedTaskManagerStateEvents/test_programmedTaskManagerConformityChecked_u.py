"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerConformityChecked
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskManagerStateEvent",
        "event": "programmed task manager conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager conformity checked event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager conformity checked event"
    }
