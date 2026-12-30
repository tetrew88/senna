"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerLifeCycleEvent
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassLifeCycleEvent, ProgrammedTaskManagerEvent)
    defaultValues = {
        "eventType": "programmedTaskManagerLifeCycleEvent",
        "event": "programmed task manager life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager life cycle event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager life cycle event"
    }
