"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerOperationEvents.programmedTaskManagerOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerOperationEvent
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerEvent,)
    defaultValues = {
        "programmedTaskManagerOperation": "",
        "eventType": "programmedTaskManagerOperationEvent",
        "event": "programmed task manager operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager operation event",
        "classDescription": "class contained all basic information/functinality of all programmed task manager operation event of the core"
    }
