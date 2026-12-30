"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskConformityChecked
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskStateEvent",
        "event": "programmed task conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task conformity checked event",
        "classDescription": "class contained all basic information/functinality of a programmed task conformity checked event"
    }
