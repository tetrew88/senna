"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerEvent
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "programmedTaskManagerEvent",
        "event": "programmed task manager event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager event",
        "classDescription": "class contained all basic information/functinality of all programmed task manager event of the core"
    }
