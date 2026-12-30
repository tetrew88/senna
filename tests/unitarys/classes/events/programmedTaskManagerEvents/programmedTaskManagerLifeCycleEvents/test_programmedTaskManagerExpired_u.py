"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerExpired
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerLifeCycleEvent,)
    defaultValues = {
        "eventType": "programmedTaskManagerLifeCycleEvent",
        "event": "programmed task manager expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager expired event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager expired event"
    }
