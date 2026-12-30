"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskRecovered import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskRecovered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskRecovered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskRecovered
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskOperationEvent,)
    defaultValues = {
        "programmedTaskProblem": "",
        "programmedTaskOperation": "watch",
        "eventType": "programmedTaskOperationEvent",
        "event": "programmed task recovered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task recovered event",
        "classDescription": "class contained all basic information/functinality of a programmed task recovered event"
    }
