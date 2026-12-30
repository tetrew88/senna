"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskInitialized
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskLifeCycleEvent,)
    defaultValues = {
        "eventType": "programmedTaskLifeCycleEvent",
        "event": "programmed task initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task initialized event",
        "classDescription": "class contained all basic information/functinality of a programmed task initialized event"
    }
