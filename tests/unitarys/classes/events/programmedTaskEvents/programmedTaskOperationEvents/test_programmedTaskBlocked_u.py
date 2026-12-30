"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskBlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskBlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskBlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskBlocked
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskOperationEvent,)
    defaultValues = {
        "programmedTaskDuration": 0.0,
        "programmedTaskOperation": "watch",
        "eventType": "programmedTaskOperationEvent",
        "event": "programmed task blocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task blocked event",
        "classDescription": "class contained all basic information/functinality of a programmed task blocked event"
    }
