"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerUpdated
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerLifeCycleEvent,)
    defaultValues = {
        "eventType": "programmedTaskManagerLifeCycleEvent",
        "event": "programmed task manager updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager updated event"
    }
