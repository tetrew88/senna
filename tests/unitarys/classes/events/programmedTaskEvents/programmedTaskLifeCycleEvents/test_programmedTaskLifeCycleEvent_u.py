"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskLifeCycleEvent
    target = ProgrammedTaskTarget()
    mothers = (ClassLifeCycleEvent, ProgrammedTaskEvent)
    defaultValues = {
        "eventType": "programmedTaskLifeCycleEvent",
        "event": "programmed task life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task life cycle event",
        "classDescription": "class contained all basic information/functinality of a programmed task life cycle event"
    }
