"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerOperationEvents.programmedTaskManagerStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerStopped
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerOperationEvent,)
    defaultValues = {
        "programmedTaskManagerOperation": "stop",
        "eventType": "programmedTaskManagerOperationEvent",
        "event": "programmed task manager stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager stopped event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager stopped event"
    }
