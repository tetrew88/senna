"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskUpdated
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskLifeCycleEvent,)
    defaultValues = {
        "eventType": "programmedTaskLifeCycleEvent",
        "event": "programmed task updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task updated event"
    }
