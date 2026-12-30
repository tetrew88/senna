"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerInitialized
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerLifeCycleEvent,)
    defaultValues = {
        "eventType": "programmedTaskManagerLifeCycleEvent",
        "event": "programmed task manager initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager initialized event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager initialized event"
    }
