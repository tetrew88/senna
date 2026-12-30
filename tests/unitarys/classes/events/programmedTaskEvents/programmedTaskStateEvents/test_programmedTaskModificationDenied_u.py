"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskModificationDenied
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "programmedTaskStateEvent",
        "event": "programmed task modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of programmed task modification denied event",
        "classDescription": "class contained all basic information/functinality of a programmed task modification denied event"
    }
