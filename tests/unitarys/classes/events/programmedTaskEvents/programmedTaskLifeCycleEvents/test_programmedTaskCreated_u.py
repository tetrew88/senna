"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskCreated
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskLifeCycleEvent,)
    defaultValues = {
        "eventType": "programmedTaskLifeCycleEvent",
        "event": "programmed task created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task created event",
        "classDescription": "class contained all basic information/functinality of a programmed task created event"
    }
