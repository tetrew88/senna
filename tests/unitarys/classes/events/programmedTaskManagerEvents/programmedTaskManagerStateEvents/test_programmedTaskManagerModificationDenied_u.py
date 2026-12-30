"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerModificationDenied
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "programmedTaskManagerStateEvent",
        "event": "programmed task manager modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of programmed task manager modification denied event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager modification denied event"
    }
