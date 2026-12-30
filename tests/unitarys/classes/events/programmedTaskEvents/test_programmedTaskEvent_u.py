"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskEvent
    target = ProgrammedTaskTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "programmedTaskEvent",
        "event": "programmed task event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task event",
        "classDescription": "class contained all basic information/functinality of all programmed task event of the core"
    }
