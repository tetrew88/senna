"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerCreated
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerLifeCycleEvent,)
    defaultValues = {
        "eventType": "programmedTaskManagerLifeCycleEvent",
        "event": "programmed task manager created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager created event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager created event"
    }
